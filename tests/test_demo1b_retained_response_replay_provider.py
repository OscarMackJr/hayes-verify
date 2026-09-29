"""Q8's replay half: 9 named tests for
`src/hayes_verify/demo1b_retained_response_replay_provider.py` (30-05).

Every test in this file writes only under pytest's `tmp_path` (P30-H10), and drives the writer
and replay together over the byte-pinned synthetic corpus -- never a live response.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1b_retained_response_replay_provider.py
"""

from __future__ import annotations

import ast
import hashlib
import json
import sys
from pathlib import Path
from typing import Final

import demo1b_recorded_github as double

from hayes_verify import demo1b_github_transport as transport
from hayes_verify import demo1b_live_platform_evidence_provider as platform_provider
from hayes_verify import demo1b_live_repository_evidence_provider as repository_provider
from hayes_verify import demo1b_retained_response_replay_provider as replay_module
from hayes_verify import demo1b_retained_response_writer as writer

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
THIS_TEST_FILE: Final[Path] = Path(__file__).resolve()
REPLAY_MODULE_FILE: Final[Path] = (
    REPO_ROOT / "src" / "hayes_verify" / "demo1b_retained_response_replay_provider.py"
)

_PERMITTED_REPLAY_IMPORT_ROOTS: Final[frozenset[str]] = frozenset(
    {"__future__", "hashlib", "json", "pathlib", "re", "typing"}
)


# -------------------------------------------------------------------------------------------
# 1. Offline replay proves the seams rebuild identical envelopes (Q8)
# -------------------------------------------------------------------------------------------


def test_replay_serves_the_seams_byte_identically(tmp_path: Path) -> None:
    fetch = double.RecordedFetch()
    retaining = writer.RetainingFetch(fetch, root=tmp_path)

    repo_result = repository_provider.LiveRepositoryEvidenceSource(
        fetch=retaining,
        commit_sha=double.COMMIT_SHA,
        acquisition_paths=("README.md", "docs/SECURITY.md"),
    )()
    platform_result = platform_provider.LivePlatformEvidenceSource(
        fetch=retaining, commit_sha=double.COMMIT_SHA
    )()

    replay = replay_module.RetainedResponseReplay(root=tmp_path)
    replayed_repo_result = repository_provider.LiveRepositoryEvidenceSource(
        fetch=replay,
        commit_sha=double.COMMIT_SHA,
        acquisition_paths=("README.md", "docs/SECURITY.md"),
    )()
    replayed_platform_result = platform_provider.LivePlatformEvidenceSource(
        fetch=replay, commit_sha=double.COMMIT_SHA
    )()

    assert replayed_repo_result == repo_result
    assert replayed_platform_result == platform_result
    assert replay.unconsumed_artifact_ids() == ()


def test_the_replayed_response_fields_equal_the_transport_response_fields() -> None:
    assert replay_module.ReplayedResponse._fields == transport.TransportResponse._fields


def test_replay_imports_no_network_capable_module_and_no_first_party_module() -> None:
    source = REPLAY_MODULE_FILE.read_text(encoding="utf-8")
    tree = ast.parse(source)
    roots: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                roots.add(alias.name.split(".")[0])
        elif isinstance(node, ast.ImportFrom) and node.module:
            roots.add(node.module.split(".")[0])
    assert roots, "vacuous derivation"
    assert roots <= _PERMITTED_REPLAY_IMPORT_ROOTS, roots - _PERMITTED_REPLAY_IMPORT_ROOTS
    assert "hayes_verify" not in roots


def test_replay_opens_no_socket_under_the_netblock(tmp_path: Path) -> None:
    assert getattr(sys, "_hayes_verify_aa4_netblock_installed", False) is True
    fetch = double.RecordedFetch()
    retaining = writer.RetainingFetch(fetch, root=tmp_path)
    retaining(transport.repository_url())

    replay = replay_module.RetainedResponseReplay(root=tmp_path)
    result = replay(transport.repository_url())
    assert result.error is None
    assert result.status == 200


# -------------------------------------------------------------------------------------------
# 2. Tampering and sequencing are refused, never raised (T-30-50)
# -------------------------------------------------------------------------------------------


def test_a_url_out_of_sequence_is_a_replay_mismatch_error_never_a_raise(tmp_path: Path) -> None:
    fetch = double.RecordedFetch()
    retaining = writer.RetainingFetch(fetch, root=tmp_path)
    retaining(transport.repository_url())
    retaining(transport.commit_url(commit_sha=double.COMMIT_SHA))

    replay = replay_module.RetainedResponseReplay(root=tmp_path)
    # RESP-0001 is the repository response; asking for the commit response first is out of
    # sequence.
    result = replay(transport.commit_url(commit_sha=double.COMMIT_SHA))
    assert result.error == "ReplayMismatch: next retained artifact is for another url"
    assert result.status is None
    assert result.body == b""


def test_a_tampered_body_is_refused_by_its_recorded_digest(tmp_path: Path) -> None:
    fetch = double.RecordedFetch()
    retaining = writer.RetainingFetch(fetch, root=tmp_path)
    retaining(transport.repository_url())
    artifact_id = retaining.artifact_ids[0]
    body_path = tmp_path / writer.RETAINED_RESPONSES_DIRNAME / f"{artifact_id}.body"
    body_path.write_bytes(b"tampered bytes, never what was actually retained")

    replay = replay_module.RetainedResponseReplay(root=tmp_path)
    result = replay(transport.repository_url())
    assert result.error == "RetainedArtifactTampered: body digest mismatch"
    assert result.status is None
    assert result.body == b""


def test_an_exhausted_or_missing_retained_set_is_classified(tmp_path: Path) -> None:
    repository_url = transport.repository_url()

    empty_root = tmp_path / "empty"
    empty_root.mkdir()
    result = replay_module.RetainedResponseReplay(root=empty_root)(repository_url)
    assert result.error == "ReplayExhausted: no retained artifact left"

    no_directory_root = tmp_path / "no-directory"
    result = replay_module.RetainedResponseReplay(root=no_directory_root)(repository_url)
    assert result.error == "ReplayExhausted: no retained artifact left"

    malformed_root = tmp_path / "malformed"
    (malformed_root / writer.RETAINED_RESPONSES_DIRNAME).mkdir(parents=True)
    (malformed_root / writer.RETAINED_RESPONSES_DIRNAME / "RESP-0001.json").write_text(
        "{not valid json at all", encoding="utf-8"
    )
    result = replay_module.RetainedResponseReplay(root=malformed_root)(repository_url)
    assert result.error is not None and result.error.startswith("ReplayUnavailable:")

    single_root = tmp_path / "single"
    fetch = double.RecordedFetch()
    retaining = writer.RetainingFetch(fetch, root=single_root)
    retaining(repository_url)
    replay = replay_module.RetainedResponseReplay(root=single_root)
    replay(repository_url)
    past_end = replay(transport.commit_url(commit_sha=double.COMMIT_SHA))
    assert past_end.error == "ReplayExhausted: no retained artifact left"


def _retain(root: Path, count: int) -> list[str]:
    fetch = double.RecordedFetch()
    retaining = writer.RetainingFetch(fetch, root=root)
    urls = [
        transport.repository_url(),
        transport.commit_url(commit_sha=double.COMMIT_SHA),
        transport.tree_url(tree_sha=double.TREE_SHA),
    ][:count]
    for url in urls:
        retaining(url)
    return urls


def _rewrite_record(root: Path, stem: str, **changes: object) -> None:
    path = root / writer.RETAINED_RESPONSES_DIRNAME / f"{stem}.json"
    record = json.loads(path.read_text(encoding="utf-8"))
    record.update(changes)
    path.write_text(json.dumps(record), encoding="utf-8")


def test_a_retained_set_not_bound_to_its_files_or_not_contiguous_is_refused(
    tmp_path: Path,
) -> None:
    """WR-03 (Phase 30 review; probe D2): `body_file` must be the bare name
    `<artifact_id>.body`, each record's `artifact_id` must be its own file stem, and the set must
    be exactly `RESP-0001..RESP-n`. Any violation refuses the whole set, classified, never
    served -- including a `body_file` escaping the retained directory with a matching digest."""
    malformed = "ReplayUnavailable: RetainedSetMalformed"
    repository_url = transport.repository_url()

    intact = tmp_path / "intact"
    _retain(intact, 3)
    assert replay_module.RetainedResponseReplay(root=intact)(repository_url).error is None

    escaping = tmp_path / "escaping"
    _retain(escaping, 1)
    outside = tmp_path / "outside_secret.txt"
    outside.write_bytes(b"bytes that live outside the retained set\n")
    _rewrite_record(
        escaping,
        "RESP-0001",
        body_file="../../outside_secret.txt",
        body_sha256=hashlib.sha256(outside.read_bytes()).hexdigest(),
        body_byte_count=outside.stat().st_size,
    )

    other_body = tmp_path / "other_body"
    _retain(other_body, 2)
    _rewrite_record(other_body, "RESP-0001", body_file="RESP-0002.body")

    renamed = tmp_path / "renamed"
    _retain(renamed, 1)
    retained_dir = renamed / writer.RETAINED_RESPONSES_DIRNAME
    (retained_dir / "RESP-0001.json").rename(retained_dir / "RESP-0005.json")
    (retained_dir / "RESP-0001.body").rename(retained_dir / "RESP-0005.body")
    _rewrite_record(renamed, "RESP-0005", body_file="RESP-0005.body")

    gap = tmp_path / "gap"
    _retain(gap, 3)
    (gap / writer.RETAINED_RESPONSES_DIRNAME / "RESP-0002.json").unlink()

    not_an_object = tmp_path / "not_an_object"
    (not_an_object / writer.RETAINED_RESPONSES_DIRNAME).mkdir(parents=True)
    (not_an_object / writer.RETAINED_RESPONSES_DIRNAME / "RESP-0001.json").write_text(
        "[]", encoding="utf-8"
    )

    for label, root in (
        ("body_file escapes the retained directory", escaping),
        ("body_file names another artifact's body", other_body),
        ("artifact_id is not its file stem", renamed),
        ("a gap in the sequence", gap),
        ("a record that is not an object", not_an_object),
    ):
        replay = replay_module.RetainedResponseReplay(root=root)
        result = replay(repository_url)
        assert result.error == malformed, label
        assert result.status is None, label
        assert result.body == b"", label
        assert replay.unconsumed_artifact_ids() == (), label


def test_every_retained_artifact_is_consumed_exactly_once(tmp_path: Path) -> None:
    fetch = double.RecordedFetch()
    retaining = writer.RetainingFetch(fetch, root=tmp_path)
    urls = [
        transport.repository_url(),
        transport.commit_url(commit_sha=double.COMMIT_SHA),
        transport.tree_url(tree_sha=double.TREE_SHA),
    ]
    for url in urls:
        retaining(url)

    full_replay = replay_module.RetainedResponseReplay(root=tmp_path)
    for url in urls:
        full_replay(url)
    assert full_replay.unconsumed_artifact_ids() == ()

    partial_replay = replay_module.RetainedResponseReplay(root=tmp_path)
    partial_replay(urls[0])
    assert partial_replay.unconsumed_artifact_ids() == (
        retaining.artifact_ids[1],
        retaining.artifact_ids[2],
    )


# -------------------------------------------------------------------------------------------
# 3. Gates
# -------------------------------------------------------------------------------------------


def test_every_declared_capability_control_names_a_gate_that_exists() -> None:
    assert replay_module.CAPABILITY_CONTROL_GATES, "empty tuple is a failure"
    tree = ast.parse(THIS_TEST_FILE.read_text(encoding="utf-8"))
    top_level_defs = {node.name for node in tree.body if isinstance(node, ast.FunctionDef)}
    for capability, test_name in replay_module.CAPABILITY_CONTROL_GATES:
        assert test_name in top_level_defs, test_name
        assert hasattr(replay_module, capability.split(".")[0]), capability
