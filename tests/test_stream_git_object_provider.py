"""Capability-boundary gates for the Phase 7 impure git object provider.

`src/hayes_verify/stream_git_object_provider.py` is one of two files in this phase permitted to
import `subprocess` (this file, for the monkeypatch target, and the provider module itself);
plan 07-03 Task 3 creates the gate that pins exactly that pair. Every mutating-verb test here
monkeypatches `subprocess.run` to a sentinel rather than executing a mutating verb -- no test in
this file ever invokes `checkout`, `reset`, `clean`, `stash`, `worktree`, `tag`, `branch`,
`update-ref`, `push`, or `status` against this repository.

This file gates the capability boundary only: the verb allowlist, the OID guard, the environment
allowlist, the config-override pin, and the no-memoization rule. It builds no throwaway git
repository -- `--basetemp=.pytest-temp` is a fixed path and two concurrent pytest runs in this
tree delete each other's live `tmp_path`, and every real-git test below reads only this
repository's own already-committed objects. The real-git decoy-repository gates
(`test_ambient_git_dir_cannot_redirect_the_stream_read`,
`test_injected_fsmonitor_config_cannot_execute_a_program`,
`test_confinement_failure_yields_a_governed_read_never_a_payload`) land in plan 07-03 Task 2,
following `tests/test_aa4_git_object_provider.py`'s existing `_decoy_repo` convention exactly.
"""

from __future__ import annotations

import json
import subprocess
from pathlib import Path

import pytest

from hayes_verify import stream_git_object_provider as provider
from hayes_verify.stream_git_object_provider import (
    ALLOWED_GIT_ENV_NAMES,
    ALLOWED_GIT_VERBS,
    GIT_CONFIG_OVERRIDES,
    OBJECT_NAME_PATTERN,
    REPOSITORY_ROOT,
    MalformedObjectNameError,
    StreamObjectSnapshotProvider,
    UnsupportedGitVerbError,
    _git_env,
    _require_object_name,
    resolve_object,
)

REPO_ROOT = Path(__file__).resolve().parents[1]
MANIFEST = REPO_ROOT / "schemas" / "stream_manifest.json"


def _manifest() -> dict:
    return json.loads(MANIFEST.read_text(encoding="utf-8-sig"))


def test_allowed_verbs_are_exactly_the_four_read_only_verbs():
    """Set equality against a literal, never containment -- a containment check would pass while
    a fifth verb sat on the list. T-7-02's and T-7-17's enforcing check."""
    assert ALLOWED_GIT_VERBS == frozenset({"cat-file", "rev-parse", "for-each-ref", "merge-base"})


@pytest.mark.parametrize(
    "verb",
    [
        "checkout",
        "reset",
        "clean",
        "stash",
        "worktree",
        "tag",
        "branch",
        "update-ref",
        "push",
        "status",
    ],
)
def test_verb_allowlist_refuses_mutating_verbs(monkeypatch, verb):
    """`status` is in this list deliberately: it is on the Phase 2 allowlist and off this one,
    and this test is what keeps the drop real rather than incidental."""

    def _fail_if_called(*args, **kwargs):
        pytest.fail(f"subprocess.run must not be invoked for a refused verb: {verb}")

    monkeypatch.setattr(subprocess, "run", _fail_if_called)

    with pytest.raises(UnsupportedGitVerbError, match=verb):
        provider._run_git(verb, repository_root=REPOSITORY_ROOT)


@pytest.mark.parametrize(
    "candidate",
    [
        "--upload-pack=x",
        "-foo",
        "HEAD",
        "",
        "ZZZZ",
        "abc",
        "f" * 41,
    ],
)
def test_malformed_object_name_is_refused_before_subprocess_is_reached(monkeypatch, candidate):
    """The boundary raises. T-7-01's enforcing check."""

    def _fail_if_called(*args, **kwargs):
        pytest.fail(f"subprocess.run must not be invoked for a malformed object name: {candidate!r}")

    monkeypatch.setattr(subprocess, "run", _fail_if_called)

    with pytest.raises(MalformedObjectNameError):
        _require_object_name(candidate)


@pytest.mark.parametrize(
    "candidate",
    [
        "--upload-pack=x",
        "-foo",
        "HEAD",
        "",
        "ZZZZ",
        "abc",
        "f" * 41,
    ],
)
def test_resolve_object_classifies_a_malformed_name_never_raises(candidate):
    """The seam classifies. Separately, and without the monkeypatch above: `resolve_object` on
    the same inputs returns `resolution_state` `"MALFORMED"` and never raises."""
    result = resolve_object(candidate, repository_root=REPOSITORY_ROOT)
    assert result["resolution_state"] == "MALFORMED"
    assert result["provider_error"] == "MALFORMED_OBJECT_NAME"


def test_the_object_name_pattern_accepts_the_forms_the_manifest_actually_pins():
    """The non-vacuity counterpart: every `commit`, `object_name`, and `recorded_form` in
    `schemas/stream_manifest.json` matches `OBJECT_NAME_PATTERN`. A guard that rejects everything
    would pass the test above and fail here."""
    import re

    pattern = re.compile(OBJECT_NAME_PATTERN)
    manifest = _manifest()

    checked = 0
    for stream in manifest["streams"].values():
        assert pattern.fullmatch(stream["commit"]), stream["commit"]
        checked += 1
        for citation in stream["citations"]:
            assert pattern.fullmatch(citation["object_name"]), citation["object_name"]
            assert pattern.fullmatch(citation["recorded_form"]), citation["recorded_form"]
            checked += 2

    assert checked >= 3 + 2 * 9


def test_the_child_git_environment_is_rebuilt_from_the_allowlist(monkeypatch):
    monkeypatch.setenv("GIT_DIR", "/somewhere/else/.git")
    monkeypatch.setenv("GIT_WORK_TREE", "/somewhere/else")
    monkeypatch.setenv("GIT_CONFIG_COUNT", "1")
    monkeypatch.setenv("GIT_CONFIG_KEY_0", "core.fsmonitor")
    monkeypatch.setenv("GIT_CONFIG_VALUE_0", "/tmp/anything")
    monkeypatch.setenv("GIT_EXEC_PATH", "/somewhere/else/libexec")

    env = _git_env()

    for denied in (
        "GIT_DIR",
        "GIT_WORK_TREE",
        "GIT_CONFIG_COUNT",
        "GIT_CONFIG_KEY_0",
        "GIT_CONFIG_VALUE_0",
        "GIT_EXEC_PATH",
    ):
        assert denied not in env

    assert env["GIT_CONFIG_NOSYSTEM"] == "1"
    assert env["GIT_TERMINAL_PROMPT"] == "0"
    assert set(env) - {"GIT_CONFIG_NOSYSTEM", "GIT_TERMINAL_PROMPT"} <= ALLOWED_GIT_ENV_NAMES


def test_the_config_overrides_are_the_seven_the_phase_two_module_carries():
    assert GIT_CONFIG_OVERRIDES == (
        "core.fsmonitor=false",
        "core.hooksPath=hayes-verify-hooks-intentionally-absent",
        "core.pager=cat",
        "core.askPass=",
        "core.sshCommand=false",
        "credential.helper=",
        "protocol.ext.allow=never",
    )
    assert "core.fsmonitor=false" in GIT_CONFIG_OVERRIDES


def test_the_provider_never_memoizes_git_results(monkeypatch):
    call_count = {"n": 0}
    real_run = subprocess.run

    def counting_run(*args, **kwargs):
        call_count["n"] += 1
        return real_run(*args, **kwargs)

    monkeypatch.setattr(subprocess, "run", counting_run)

    instance = StreamObjectSnapshotProvider(
        stream_id="aa4",
        commit="c40a4eb8cbd78d1023c51e7f59a9b447a130fd8b",
        artifact_paths=("schemas/aa4_one_run_authorization.json",),
        citations=(),
        repository_root=REPOSITORY_ROOT,
    )
    instance()
    first_count = call_count["n"]
    assert first_count > 0
    instance()
    second_count = call_count["n"]

    assert second_count > first_count
