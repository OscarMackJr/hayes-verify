"""Capability-control gates for the Phase 15 dual-repository git reader (D15-03).

`src/hayes_verify/demo0_git_reader.py` already exists when this file is written (Task 1 of this
plan); every test here proves a control the module's own docstring claims actually fires, rather
than reading as a description of intent -- this repository's own CLAUDE.md rule ("a mitigation
must name what enforces it"). Every test that monkeypatches `subprocess.run` does so to a
recording or failing sentinel; no test in this file ever invokes a write-shaped git verb against
either repository.

Positive checks and their non-vacuity legs are separate, adjacent functions -- never one function
with two halves -- following `tests/test_portfolio_enforced_claim_gate.py::test_the_swept_module_
discovery_pin_is_not_vacuous`'s house convention, so a red run's failing test name alone says
which direction broke. `test_commit_drift_from_pin_is_computed_not_a_literal` is the drift
non-vacuity leg `.planning/phases/15-authority-resolution-discovery/15-VALIDATION.md` names.

Threat-model coverage: T-15-01 (argument-injection fence), T-15-02 (environment rebuild), T-15-03
(config-override completeness), T-15-04 (`check-ignore` exit-code triage), T-15-05 (verb
allowlist), T-15-19 (drift computed, not literal), T-15-20 (`describe` argv, not merely the
value it returns).
"""

from __future__ import annotations

import re
import subprocess
from pathlib import Path
from typing import Final

import pytest

from hayes_verify import demo0_git_reader as reader
from hayes_verify.demo0_git_reader import (
    ALLOWED_GIT_ENV_NAMES,
    ALLOWED_GIT_VERBS,
    GIT_CONFIG_OVERRIDES,
    RECORDED_EMS_PIN,
    UnsupportedGitVerbError,
    _check_ignore_state,
    _git_env,
    _run_git,
    path_git_state,
    read_blob_bytes_at,
    resolve_dirty_paths,
    resolve_latest_tag,
    resolve_repository_identity,
)

_HAYES_ROOT: Final[Path] = Path(".")
_EMS_ROOT: Final[Path] = Path("../ems")

# A write-verb set declared locally, never imported from the module under test -- an accidental
# shared reference here would make the disjointness assertion below check nothing.
_WRITE_VERBS: Final[frozenset[str]] = frozenset(
    {
        "push",
        "commit",
        "merge",
        "clean",
        "reset",
        "stash",
        "checkout",
        "add",
        "rm",
        "tag",
        "config",
        "fetch",
        "pull",
        "apply",
        "cherry-pick",
        "rebase",
        "gc",
        "worktree",
    }
)


def _argv_recorder(captured: list[list[str]]):
    """A `subprocess.run` replacement that records the argv it was called with and returns a
    successful, empty `CompletedProcess` -- never a real subprocess, never a real git call."""

    def _recorder(argv, **kwargs):
        captured.append(list(argv))
        return subprocess.CompletedProcess(argv, 0, stdout=b"", stderr=b"")

    return _recorder


# ---------------------------------------------------------------------------------------------
# T-15-05: the verb allowlist
# ---------------------------------------------------------------------------------------------


def test_the_allowlist_is_exactly_the_six_declared_verbs():
    """Set equality against a literal, never containment, plus disjointness from an 18-name
    write-verb set. `tag` sits in `_WRITE_VERBS` because `git tag <name>` creates a tag -- one
    more reason D15-18's `describe` is the better sixth verb."""
    assert ALLOWED_GIT_VERBS == frozenset(
        {"status", "describe", "rev-parse", "cat-file", "ls-files", "check-ignore"}
    )
    assert ALLOWED_GIT_VERBS.isdisjoint(_WRITE_VERBS)


def test_an_unallowlisted_verb_raises_before_any_subprocess_call(monkeypatch):
    """The monkeypatched sentinel is what makes the ordering claim ("checked *before*
    `subprocess.run`") falsifiable rather than a reading of the source."""

    def _fail_if_called(*args, **kwargs):
        pytest.fail("subprocess.run must not be invoked for a refused verb")

    monkeypatch.setattr(reader.subprocess, "run", _fail_if_called)

    with pytest.raises(UnsupportedGitVerbError):
        _run_git("push", repository_root=_HAYES_ROOT)


# ---------------------------------------------------------------------------------------------
# T-15-02: the environment rebuild
# ---------------------------------------------------------------------------------------------


def test_the_git_environment_is_rebuilt_from_the_allowlist_not_filtered_from_ambient(monkeypatch):
    monkeypatch.setenv("GIT_DIR", "/somewhere/else/.git")
    monkeypatch.setenv("GIT_WORK_TREE", "/somewhere/else")
    monkeypatch.setenv("HAYES_VERIFY_JUNK_ENV_NAME", "anything")

    env = _git_env()

    assert "GIT_DIR" not in env
    assert "GIT_WORK_TREE" not in env
    assert "HAYES_VERIFY_JUNK_ENV_NAME" not in env
    assert env["GIT_CONFIG_NOSYSTEM"] == "1"
    assert env["GIT_TERMINAL_PROMPT"] == "0"
    assert set(env) - {"GIT_CONFIG_NOSYSTEM", "GIT_TERMINAL_PROMPT"} <= ALLOWED_GIT_ENV_NAMES


# ---------------------------------------------------------------------------------------------
# T-15-03: the config-override tuple
# ---------------------------------------------------------------------------------------------


def test_every_invocation_carries_the_full_config_override_tuple(monkeypatch):
    captured: list[list[str]] = []
    monkeypatch.setattr(reader.subprocess, "run", _argv_recorder(captured))

    _run_git("status", "--porcelain", repository_root=_HAYES_ROOT)

    assert captured, "no subprocess call was recorded"
    argv = captured[0]
    verb_index = argv.index("status")
    for override in GIT_CONFIG_OVERRIDES:
        override_index = argv.index(override)
        assert argv[override_index - 1] == "-c"
        assert override_index < verb_index


# ---------------------------------------------------------------------------------------------
# T-15-01: the argument-injection fence
# ---------------------------------------------------------------------------------------------


def _calls_carrying(captured: list[list[str]], needle: str) -> list[list[str]]:
    """Only the captured argvs that actually carry `needle` in their final argument -- excludes
    `repository_root_confirmed`'s own `rev-parse --show-toplevel` call, which carries no
    path-shaped argument at all and so needs no fence."""
    return [argv for argv in captured if needle in argv[-1]]


def test_every_path_argument_is_fenced_behind_a_bare_double_dash(monkeypatch):
    captured: list[list[str]] = []
    monkeypatch.setattr(reader.subprocess, "run", _argv_recorder(captured))

    path_git_state("registry/control_catalog.yaml", repository_root=_EMS_ROOT)
    read_blob_bytes_at(
        RECORDED_EMS_PIN, "registry/control_catalog.yaml", repository_root=_EMS_ROOT
    )

    path_calls = _calls_carrying(captured, "registry/control_catalog.yaml")
    assert path_calls, "no path-bearing subprocess call was recorded"
    for argv in path_calls:
        assert argv[-2] == "--", (
            f"path-shaped argument is not immediately fenced by a bare '--': {argv}"
        )

    captured.clear()
    injected = "--upload-pack=touch-pwned"
    path_git_state(injected, repository_root=_EMS_ROOT)
    read_blob_bytes_at(RECORDED_EMS_PIN, injected, repository_root=_EMS_ROOT)

    injected_calls = _calls_carrying(captured, injected)
    assert injected_calls, "no path-bearing subprocess call was recorded for the injected path"
    for argv in injected_calls:
        dash_index = argv.index("--")
        injected_index = len(argv) - 1
        assert dash_index < injected_index


def test_a_malformed_commit_name_never_reaches_the_argv(monkeypatch):
    def _fail_if_called(*args, **kwargs):
        pytest.fail("subprocess.run must not be invoked for a malformed commit name")

    monkeypatch.setattr(reader.subprocess, "run", _fail_if_called)

    result = read_blob_bytes_at("--upload-pack=x", "p", repository_root=_HAYES_ROOT)
    assert result is None


# ---------------------------------------------------------------------------------------------
# T-15-04: `check-ignore`'s three-way exit code (15-RESEARCH.md Pitfall 2)
# ---------------------------------------------------------------------------------------------


def test_check_ignore_state_distinguishes_ignored_not_ignored_and_read_failure(monkeypatch):
    def _fake_run_git(rc):
        def _run(verb, *args, repository_root):
            return rc, b"", ""

        return _run

    monkeypatch.setattr(reader, "_run_git", _fake_run_git(0))
    assert _check_ignore_state("some/path", repository_root=_HAYES_ROOT) == "ignored"

    monkeypatch.setattr(reader, "_run_git", _fake_run_git(1))
    assert _check_ignore_state("some/path", repository_root=_HAYES_ROOT) == "not_ignored"

    monkeypatch.setattr(reader, "_run_git", _fake_run_git(128))
    assert _check_ignore_state("some/path", repository_root=_HAYES_ROOT) == "read_failed"


# ---------------------------------------------------------------------------------------------
# AUTH-01: live dual-repository identity resolution
# ---------------------------------------------------------------------------------------------


def test_the_reader_resolves_both_repository_identities_live():
    """Neither commit value is pinned -- a value pin would go permanently red the next time
    either repository advances, and would prove transcription rather than resolution."""
    hayes = resolve_repository_identity(
        repository_root=_HAYES_ROOT, recorded_pin=RECORDED_EMS_PIN
    )
    ems = resolve_repository_identity(repository_root=_EMS_ROOT, recorded_pin=RECORDED_EMS_PIN)

    for identity in (hayes, ems):
        assert identity["provider_error"] is None
        assert re.fullmatch(reader.OBJECT_NAME_PATTERN, identity["commit"])
        assert len(identity["commit"]) == 40
        assert identity["branch"]

    assert hayes["commit"] != ems["commit"]


def test_commit_drift_from_pin_is_computed_not_a_literal(monkeypatch):
    """T-15-19's non-vacuity leg, its own adjacent function per the house rule. Both directions
    are asserted, so a field hard-coded to either literal fails."""
    fabricated_commit = "0" * 40

    def _fabricated_head(*, repository_root):
        return {"commit": fabricated_commit, "provider_error": None}

    monkeypatch.setattr(reader, "resolve_head_commit", _fabricated_head)
    drifted = resolve_repository_identity(
        repository_root=_EMS_ROOT, recorded_pin=RECORDED_EMS_PIN
    )
    assert drifted["commit_drift_from_pin"] is True

    def _matching_head(*, repository_root):
        return {"commit": RECORDED_EMS_PIN, "provider_error": None}

    monkeypatch.setattr(reader, "resolve_head_commit", _matching_head)
    matched = resolve_repository_identity(
        repository_root=_EMS_ROOT, recorded_pin=RECORDED_EMS_PIN
    )
    assert matched["commit_drift_from_pin"] is False


# ---------------------------------------------------------------------------------------------
# T-15-20: `resolve_latest_tag` runs `describe`, not `tag --sort=-creatordate`
# ---------------------------------------------------------------------------------------------


def test_the_latest_tag_field_records_the_describe_command_that_produced_it(monkeypatch):
    """A value assertion alone cannot distinguish D15-18's ruling from the rejected
    `tag --sort=-creatordate` reading, because both commands return the same tag against
    `../ems` today (measured at plan time)."""
    result = resolve_latest_tag(repository_root=_EMS_ROOT)
    assert result["tag_command"] == "git describe --tags --abbrev=0"

    captured: list[list[str]] = []
    monkeypatch.setattr(reader.subprocess, "run", _argv_recorder(captured))

    resolve_latest_tag(repository_root=_EMS_ROOT)

    assert captured, "no subprocess call was recorded"
    argv = captured[0]
    verb_index = argv.index("describe")
    assert argv[verb_index + 1 :] == ["--tags", "--abbrev=0"]


# ---------------------------------------------------------------------------------------------
# AUTH-01: both dirty-path counts, and the named authoritative field
# ---------------------------------------------------------------------------------------------


def test_both_dirty_path_counts_are_emitted_and_the_authoritative_one_is_named():
    """Do not assert any absolute count for `../ems` -- it is a live sibling worktree whose dirty
    count changes without notice."""
    result = resolve_dirty_paths(repository_root=_EMS_ROOT)

    assert isinstance(result["dirty_path_count_raw"], int)
    assert isinstance(result["dirty_path_count_filtered"], int)
    assert result["dirty_path_count_filtered"] <= result["dirty_path_count_raw"]
    assert result["filtered_path_patterns"]
    assert result["authoritative_dirty_path_count_field"] == "dirty_path_count_raw"

    recomputed = tuple(
        line
        for line in result["dirty_paths"]
        if not any(pattern in line for pattern in result["filtered_path_patterns"])
    )
    assert len(recomputed) == result["dirty_path_count_filtered"]
