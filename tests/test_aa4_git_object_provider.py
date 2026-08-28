"""Fixture suite for the one deliberately impure Phase 2 module.

`src/hayes_verify/aa4_git_object_provider.py` is the single module in Phase 2 permitted to
import `subprocess` (D2-07); no purity constraint applies to it or to this test file. Every
mutating-verb test here monkeypatches `subprocess.run` to a sentinel rather than executing a
mutating verb -- no test in this file ever invokes `checkout`, `reset`, `clean`, or `stash`
against this repository. No test performs a network call or uses the `gh` CLI.

The three CR-02/CR-03 confinement gates at the end of this file each build a throwaway decoy
repository under pytest's `tmp_path`. That is the only repository other than this one any test
here touches, it is created and destroyed by the test, and it exists precisely so the redirect
being guarded against can be attempted somewhere harmless. Because `addopts` sets
`--basetemp=.pytest-temp`, that location is inside `REPOSITORY_ROOT` -- but under a gitignored
directory, so a decoy is never a tracked path and never appears in `git status`. The protected
worktree is never a decoy's `repository_root`, and no decoy test writes to any tracked path
(T-1-11).

Per this plan's wave-isolation requirement, no test in this file references the Phase 2
binding artifact committed by the sibling plan in the same wave -- every real-git test here
reads `schemas/aa4_governed_result.schema.json`, which existed at `HEAD` before Phase 2 began.
"""

from __future__ import annotations

import json
import subprocess
from pathlib import Path

import pytest

from hayes_verify.aa4_git_object_provider import (
    ALLOWED_GIT_ENV_NAMES,
    ALLOWED_GIT_VERBS,
    GIT_CONFIG_OVERRIDES,
    GIT_SUBPROCESS_TIMEOUT_SECONDS,
    REPOSITORY_CONFINEMENT_FAILED,
    REPOSITORY_ROOT,
    GitObjectSnapshotProvider,
    UnsupportedGitVerbError,
    _git_env,
    _run_git,
    committed_blob_exists,
    read_committed_blob_bytes,
    read_head_revision,
    repository_root_confirmed,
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

    def fake_run(cmd, capture_output, check, env, timeout):
        captured["cmd"] = cmd
        captured["capture_output"] = capture_output
        captured["check"] = check
        captured["env"] = env
        captured["timeout"] = timeout
        return DummyCompleted()

    monkeypatch.setattr(subprocess, "run", fake_run)

    expected_config: list[str] = []
    for override in GIT_CONFIG_OVERRIDES:
        expected_config += ["-c", override]

    for verb in sorted(ALLOWED_GIT_VERBS):
        _run_git(verb, "extra-arg", repository_root=REPOSITORY_ROOT)
        assert captured["cmd"] == [
            "git",
            "-C",
            str(REPOSITORY_ROOT),
            *expected_config,
            verb,
            "extra-arg",
        ]
        assert captured["capture_output"] is True
        assert captured["check"] is False
        assert captured["timeout"] == GIT_SUBPROCESS_TIMEOUT_SECONDS
        # Every `-c` override precedes the verb; git ignores them otherwise.
        assert captured["cmd"].index(verb) > max(
            index for index, token in enumerate(captured["cmd"]) if token == "-c"
        )


def test_git_env_is_an_allowlist_not_an_inherited_environment(monkeypatch):
    """CR-02/CR-03's shared root: the child git's environment is rebuilt, not filtered."""
    monkeypatch.setenv("GIT_DIR", "/somewhere/else/.git")
    monkeypatch.setenv("GIT_WORK_TREE", "/somewhere/else")
    monkeypatch.setenv("GIT_CONFIG_COUNT", "1")
    monkeypatch.setenv("GIT_CONFIG_KEY_0", "core.fsmonitor")
    monkeypatch.setenv("GIT_CONFIG_VALUE_0", "/tmp/anything")
    monkeypatch.setenv("GIT_EXEC_PATH", "/somewhere/else/libexec")
    monkeypatch.setenv("HAYES_VERIFY_UNRELATED", "carried-nowhere")

    env = _git_env()

    for denied in (
        "GIT_DIR",
        "GIT_WORK_TREE",
        "GIT_CONFIG_COUNT",
        "GIT_CONFIG_KEY_0",
        "GIT_CONFIG_VALUE_0",
        "GIT_EXEC_PATH",
        "HAYES_VERIFY_UNRELATED",
    ):
        assert denied not in env

    assert env["GIT_CONFIG_NOSYSTEM"] == "1"
    assert set(env) - {"GIT_CONFIG_NOSYSTEM", "GIT_TERMINAL_PROMPT"} <= ALLOWED_GIT_ENV_NAMES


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


# ---- CR-02 / CR-03: the allowlist bounds the verb; these bound the capability -------------------
#
# Each gate below carries a positive control asserting the attack it guards actually works against
# an unprotected git in this environment. Without that, a gate passes whenever the vector merely
# fails to reproduce -- an intention wearing a mitigation's name, which is the exact defect
# CLAUDE.md exists to refuse. A control that does not fire skips the test rather than passing it.


def _git(*args: str, cwd: Path) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *args], cwd=str(cwd), capture_output=True, check=True)


def _decoy_repo(tmp_path: Path) -> tuple[Path, str]:
    """A throwaway repository carrying a deliberately wrong binding artifact.

    Located under pytest's `tmp_path`. Note that `addopts = "--basetemp=.pytest-temp"` makes that
    path relative to rootdir, so a decoy does sit *inside* `REPOSITORY_ROOT` -- under the
    gitignored `.pytest-temp/`. What holds is the property that matters: a decoy is never a
    tracked path, never appears in `git status`, and the protected worktree is never a decoy's
    `repository_root` (T-1-11). An earlier version of this docstring said "never under
    REPOSITORY_ROOT", which was false as written.
    """
    root = tmp_path / "decoy"
    (root / "schemas").mkdir(parents=True)
    (root / "schemas" / "aa4_ctrl039_target_binding.json").write_text(
        json.dumps(
            {
                "artifact_id": "AA4-CTRL039-TARGET-BINDING-1.0.0",
                "schema_version": "1.0.0",
                "target": {
                    "repository_registry_identity": "REPO-666",
                    "repository_identity": "decoy-org/decoy-repo",
                    "immutable_repository_revision": "f" * 40,
                    "scope": "DECOY_SCOPE",
                },
                "reviewer_identity": "decoy-reviewer",
            }
        ),
        encoding="utf-8",
    )
    _git("init", "-q", cwd=root)
    _git("config", "user.email", "decoy@example.invalid", cwd=root)
    _git("config", "user.name", "Decoy", cwd=root)
    _git("add", "-A", cwd=root)
    _git("commit", "-q", "-m", "decoy binding", cwd=root)
    head = subprocess.run(
        ["git", "rev-parse", "HEAD"], cwd=str(root), capture_output=True, check=True
    )
    return root, head.stdout.decode("utf-8").strip()


def test_ambient_git_dir_cannot_redirect_the_binding(tmp_path, monkeypatch):
    """CR-02. `GIT_DIR` outranks `-C`, so before the environment allowlist an ambient variable
    reconstructed the frozen tuple from any repository at all -- with `codes == []`,
    `binding_source_ref` still `"HEAD"`, and `READY_STATIC` reachable. A record indistinguishable
    from a legitimate one. This is threat T-1-28's shape applied to the control's own provenance.
    """
    decoy, decoy_head = _decoy_repo(tmp_path)
    baseline = GitObjectSnapshotProvider()()

    monkeypatch.setenv("GIT_DIR", str(decoy / ".git"))
    monkeypatch.setenv("GIT_WORK_TREE", str(decoy))

    control = subprocess.run(
        ["git", "rev-parse", "HEAD"], cwd=str(REPOSITORY_ROOT), capture_output=True, check=False
    )
    if control.returncode != 0 or control.stdout.decode("utf-8").strip() != decoy_head:
        pytest.skip("ambient GIT_DIR does not redirect an unscrubbed git here; gate unprovable")

    redirected = GitObjectSnapshotProvider()()

    assert redirected["head_revision"] != decoy_head
    assert redirected["head_revision"] == baseline["head_revision"]
    assert redirected["committed_blob_parsed"] == baseline["committed_blob_parsed"]


def _marker_program(tmp_path: Path, marker: Path) -> Path:
    # A POSIX `sh` script on every platform, including Windows: git runs a `core.fsmonitor` hook
    # through its own bundled shell, so a `.bat` is never invoked and would make this gate skip
    # rather than fire. Forward slashes for the same reason -- a Windows backslash path inside a
    # double-quoted sh string is read as escape sequences.
    program = tmp_path / "fsmon.sh"
    program.write_text(
        f'#!/bin/sh\necho EXECUTED > "{marker.as_posix()}"\n',
        encoding="utf-8",
        newline="\n",
    )
    program.chmod(0o755)
    return program


def test_injected_fsmonitor_config_cannot_execute_a_program(tmp_path, monkeypatch):
    """CR-03. `core.fsmonitor` turns the allowlisted, read-only `status` verb into a process
    launcher, and `GIT_CONFIG_COUNT`/`GIT_CONFIG_KEY_n` inject it from the environment alone --
    no repository or file access needed. `UnsupportedGitVerbError` is never raised, because no
    refused verb is ever requested. Pointed at `REPOSITORY_ROOT`, the launched program would have
    exactly the destructive power over the Wave 2D paths that `ALLOWED_GIT_VERBS` exists to deny.
    """
    decoy, _head = _decoy_repo(tmp_path)
    marker = tmp_path / "marker.txt"
    program = _marker_program(tmp_path, marker)

    monkeypatch.setenv("GIT_CONFIG_COUNT", "1")
    monkeypatch.setenv("GIT_CONFIG_KEY_0", "core.fsmonitor")
    # Forward slashes again: git hands this value to its bundled sh, which reads a Windows
    # backslash path as escape sequences and fails to find the program -- making the gate skip on
    # a technicality while the vector itself is wide open.
    monkeypatch.setenv("GIT_CONFIG_VALUE_0", program.as_posix())

    subprocess.run(
        ["git", "status", "--porcelain"], cwd=str(decoy), capture_output=True, check=False
    )
    if not marker.exists():
        pytest.skip("core.fsmonitor does not execute a program here; gate unprovable")
    marker.unlink()

    assert worktree_matches_head("schemas", decoy) is True
    assert not marker.exists(), (
        "an allowlisted read-only verb executed an injected program: the verb allowlist bounds "
        "the verb, not the capability"
    )


def test_confinement_failure_yields_a_governed_snapshot_never_a_binding(tmp_path):
    """The third control, behind the environment allowlist: the child git must agree its toplevel
    is the root this provider was constructed with."""
    assert repository_root_confirmed(REPOSITORY_ROOT) is True
    # A subdirectory of a real repository is the sharper case: git resolves happily, and reports
    # a toplevel that is not the root the provider was handed.
    assert repository_root_confirmed(REPOSITORY_ROOT / "schemas") is False
    assert repository_root_confirmed(tmp_path) is False

    snapshot = GitObjectSnapshotProvider(repository_root=REPOSITORY_ROOT / "schemas")()

    assert snapshot["committed_blob_parse_error"] == REPOSITORY_CONFINEMENT_FAILED
    assert snapshot["committed_blob_present"] is False
    assert snapshot["committed_blob_parsed"] is None
    assert snapshot["head_revision"] == ""
    # The contract does not widen: still exactly the seven keys.
    assert len(snapshot) == 7
