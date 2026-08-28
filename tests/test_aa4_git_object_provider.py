"""Fixture suite for the one deliberately impure Phase 2 module.

`src/hayes_verify/aa4_git_object_provider.py` is the single module in Phase 2 permitted to
import `subprocess` (D2-07); no purity constraint applies to it or to this test file. Every
mutating-verb test here monkeypatches `subprocess.run` to a sentinel rather than executing a
mutating verb -- no test in this file ever invokes `checkout`, `reset`, `clean`, or `stash`
against this repository. No test performs a network call, uses the `gh` CLI, or touches any
repository other than this one.

Per this plan's wave-isolation requirement, no test in this file references the Phase 2
binding artifact committed by the sibling plan in the same wave -- every real-git test here
reads `schemas/aa4_governed_result.schema.json`, which existed at `HEAD` before Phase 2 began.
"""

from __future__ import annotations

import subprocess

import pytest

from hayes_verify.aa4_git_object_provider import (
    ALLOWED_GIT_VERBS,
    REPOSITORY_ROOT,
    GitObjectSnapshotProvider,
    UnsupportedGitVerbError,
    _run_git,
    committed_blob_exists,
    read_committed_blob_bytes,
    read_head_revision,
    worktree_matches_head,
)


class DummyCompleted:
    def __init__(self, returncode: int = 0, stdout: bytes = b"", stderr: bytes = b""):
        self.returncode = returncode
        self.stdout = stdout
        self.stderr = stderr


@pytest.mark.parametrize("verb", ["checkout", "reset", "clean", "stash"])
def test_verb_allowlist_refuses_mutating_verbs(monkeypatch, verb):
    def _fail_if_called(*args, **kwargs):
        pytest.fail(f"subprocess.run must not be invoked for a refused verb: {verb}")

    monkeypatch.setattr(subprocess, "run", _fail_if_called)

    with pytest.raises(UnsupportedGitVerbError, match=verb):
        _run_git(verb, repository_root=REPOSITORY_ROOT)


@pytest.mark.parametrize(
    "verb", ["push", "merge", "commit", "rm", "config", "fetch"]
)
def test_verb_allowlist_refuses_every_verb_not_on_the_list(monkeypatch, verb):
    def _fail_if_called(*args, **kwargs):
        pytest.fail(f"subprocess.run must not be invoked for a refused verb: {verb}")

    monkeypatch.setattr(subprocess, "run", _fail_if_called)

    with pytest.raises(UnsupportedGitVerbError, match=verb):
        _run_git(verb, repository_root=REPOSITORY_ROOT)


def test_allowed_verbs_are_exactly_the_three_read_only_verbs():
    assert ALLOWED_GIT_VERBS == frozenset({"cat-file", "rev-parse", "status"})


def test_allowlisted_verb_reaches_subprocess_with_expected_argv(monkeypatch):
    captured = {}

    def fake_run(cmd, capture_output, check):
        captured["cmd"] = cmd
        captured["capture_output"] = capture_output
        captured["check"] = check
        return DummyCompleted()

    monkeypatch.setattr(subprocess, "run", fake_run)

    for verb in sorted(ALLOWED_GIT_VERBS):
        _run_git(verb, "extra-arg", repository_root=REPOSITORY_ROOT)
        assert captured["cmd"] == ["git", "-C", str(REPOSITORY_ROOT), verb, "extra-arg"]
        assert captured["capture_output"] is True
        assert captured["check"] is False


def test_provider_never_memoizes_git_results(monkeypatch):
    call_count = {"n": 0}
    real_run = subprocess.run

    def counting_run(*args, **kwargs):
        call_count["n"] += 1
        return real_run(*args, **kwargs)

    monkeypatch.setattr(subprocess, "run", counting_run)

    provider = GitObjectSnapshotProvider(artifact_path="schemas/aa4_governed_result.schema.json")
    provider()
    first_count = call_count["n"]
    assert first_count > 0
    provider()
    second_count = call_count["n"]

    assert second_count == first_count * 2


def test_absent_path_is_reported_absent_not_clean():
    provider = GitObjectSnapshotProvider(artifact_path="schemas/does_not_exist.json")
    snapshot = provider()

    assert snapshot["committed_blob_present"] is False
    assert snapshot["worktree_matches_head"] is True


def test_committed_blob_round_trips_from_head():
    path = "schemas/aa4_governed_result.schema.json"
    assert committed_blob_exists(path, REPOSITORY_ROOT) is True

    blob_bytes = read_committed_blob_bytes(path, REPOSITORY_ROOT)
    assert blob_bytes is not None
    assert b"\r" not in blob_bytes

    provider = GitObjectSnapshotProvider(artifact_path=path)
    snapshot = provider()
    assert snapshot["committed_blob_present"] is True
    assert isinstance(snapshot["committed_blob_parsed"], dict)
    assert "checks" in snapshot["committed_blob_parsed"]["properties"]
    assert snapshot["committed_blob_parse_error"] is None


def test_unparsable_blob_is_reported_not_raised():
    path = "CLAUDE.md"
    assert committed_blob_exists(path, REPOSITORY_ROOT) is True

    provider = GitObjectSnapshotProvider(artifact_path=path)
    snapshot = provider()

    assert snapshot["committed_blob_present"] is True
    assert snapshot["committed_blob_parsed"] is None
    assert isinstance(snapshot["committed_blob_parse_error"], str)
    assert snapshot["committed_blob_parse_error"] != ""


def test_snapshot_contract_keys_are_exactly_seven():
    provider = GitObjectSnapshotProvider(artifact_path="schemas/aa4_governed_result.schema.json")
    snapshot = provider()

    assert sorted(snapshot) == [
        "artifact_path",
        "artifact_source_ref",
        "committed_blob_parse_error",
        "committed_blob_parsed",
        "committed_blob_present",
        "head_revision",
        "worktree_matches_head",
    ]


def test_read_head_revision_is_forty_hex_characters():
    revision = read_head_revision(REPOSITORY_ROOT)
    assert len(revision) == 40
    assert all(c in "0123456789abcdef" for c in revision)


def test_worktree_matches_head_true_for_clean_tracked_path():
    assert worktree_matches_head("schemas/aa4_governed_result.schema.json", REPOSITORY_ROOT) is True
