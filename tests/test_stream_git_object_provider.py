"""Capability-boundary and real-git gates for the Phase 7 impure git object provider.

`src/hayes_verify/stream_git_object_provider.py` is one of two files in this phase permitted to
import `subprocess` (this file, for the monkeypatch target and the decoy-repository helpers, and
the provider module itself); `tests/test_stream_phase_governance.py`'s
`test_the_provider_is_the_only_phase_seven_module_importing_a_network_capable_module` (07-03
Task 3) creates the gate that pins exactly that pair. Every mutating-verb test in the
capability-boundary section below monkeypatches `subprocess.run` to a sentinel rather than
executing a mutating verb -- no test in this file ever invokes `checkout`, `reset`, `clean`,
`stash`, `worktree`, `tag`, `branch`, `update-ref`, `push`, or `status` against this repository.

Below the capability-boundary section, 07-03 Task 1 adds real-git resolution/hash-identity tests
(no monkeypatch, no decoy -- these drive the real provider against `REPOSITORY_ROOT`) and 07-03
Task 2 adds the three confinement gates, each building a throwaway decoy repository under
pytest's `tmp_path`. Because `addopts` sets `--basetemp=.pytest-temp`, that location is inside
`REPOSITORY_ROOT` but under a gitignored directory, so a decoy is never a tracked path and never
appears in `git status` -- the same property `tests/test_aa4_git_object_provider.py`'s own
`_decoy_repo` docstring records, and whose helper shape this file copies rather than reinvents.
"""

from __future__ import annotations

import hashlib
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
    REPOSITORY_CONFINEMENT_FAILED,
    REPOSITORY_ROOT,
    MalformedObjectNameError,
    StreamObjectSnapshotProvider,
    UnsupportedGitVerbError,
    _git_env,
    _require_object_name,
    read_blob_at,
    read_object_bytes,
    repository_root_confirmed,
    resolve_object,
)

REPO_ROOT = Path(__file__).resolve().parents[1]
MANIFEST = REPO_ROOT / "schemas" / "stream_manifest.json"


def _manifest() -> dict:
    return json.loads(MANIFEST.read_text(encoding="utf-8-sig"))


# The manifest is read once at module level so every parametrization below is *derived* from its
# current on-disk content -- a manifest edit that drops a citation shrinks the collected test count
# visibly (T-7-33's enforcing check), rather than a hand-copied literal list silently drifting from
# the file it claims to describe.
_MANIFEST_DATA: dict = _manifest()

_STREAM_COMMITS: list[tuple[str, str]] = [
    (stream_id, stream["commit"]) for stream_id, stream in _MANIFEST_DATA["streams"].items()
]

_ALL_CITATIONS: list[tuple[str, dict]] = [
    (stream_id, citation)
    for stream_id, stream in _MANIFEST_DATA["streams"].items()
    for citation in stream["citations"]
]

_ABBREVIATED_CITATIONS: list[tuple[str, dict]] = [
    (stream_id, citation)
    for stream_id, citation in _ALL_CITATIONS
    if len(citation["recorded_form"]) < 40
]

_STREAM_ARTIFACTS: list[tuple[str, str, str]] = [
    (stream_id, stream["commit"], artifact_path)
    for stream_id, stream in _MANIFEST_DATA["streams"].items()
    for artifact_path in stream["artifacts"]
]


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
        pytest.fail(
            f"subprocess.run must not be invoked for a malformed object name: {candidate!r}"
        )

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


# ---- 07-03 Task 1: real-git resolution, blob reads and hash identity -------------------------
#
# No monkeypatch and no decoy repository below -- these drive the real provider against
# `REPOSITORY_ROOT`. D7-03's live-object-store half at provider level; the reader-level form is
# created by plan 07-08.


@pytest.mark.parametrize("stream_id,commit", _STREAM_COMMITS, ids=[s for s, _ in _STREAM_COMMITS])
def test_each_pinned_stream_commit_resolves_to_a_commit_object(stream_id, commit):
    result = resolve_object(commit, repository_root=REPOSITORY_ROOT)
    assert result["resolution_state"] == "RESOLVED"
    assert result["object_type"] == "commit"
    assert result["match_count"] == 1
    assert result["object_name"] == commit


@pytest.mark.parametrize(
    "stream_id,citation",
    _ALL_CITATIONS,
    ids=[f"{stream_id}:{citation['cited_by_field']}" for stream_id, citation in _ALL_CITATIONS],
)
def test_every_manifest_citation_resolves_with_the_recorded_object_type(stream_id, citation):
    """REF-01's provider-level enforcing check. Parametrized so all nine D7-16 citations are
    individually collected, individually named pytest instances -- T-7-33's non-vacuity guard."""
    result = resolve_object(citation["recorded_form"], repository_root=REPOSITORY_ROOT)
    assert result["resolution_state"] == "RESOLVED"
    assert result["object_name"] == citation["object_name"]
    assert result["object_type"] == citation["object_type"]


def test_nine_citations_are_collected_individually():
    """Non-vacuity guard for the parametrization above: exactly nine manifest citations exist
    today (D7-16), so the collected instance count of the test above is exactly nine."""
    assert len(_ALL_CITATIONS) == 9


@pytest.mark.parametrize(
    "stream_id,citation",
    _ABBREVIATED_CITATIONS,
    ids=[
        f"{stream_id}:{citation['cited_by_field']}"
        for stream_id, citation in _ABBREVIATED_CITATIONS
    ],
)
def test_each_recorded_abbreviation_expands_to_exactly_one_object(stream_id, citation):
    """D7-01's and D7-17's expansion claim, made executable."""
    result = resolve_object(citation["recorded_form"], repository_root=REPOSITORY_ROOT)
    assert result["match_count"] == 1
    assert result["object_name"] == citation["object_name"]


def test_six_abbreviations_are_collected_individually():
    assert len(_ABBREVIATED_CITATIONS) == 6


@pytest.mark.parametrize(
    "stream_id,commit,artifact_path",
    _STREAM_ARTIFACTS,
    ids=[f"{s}:{p}" for s, _c, p in _STREAM_ARTIFACTS],
)
def test_each_stream_artifact_is_present_at_its_pinned_commit(stream_id, commit, artifact_path):
    result = read_blob_at(commit, artifact_path, repository_root=REPOSITORY_ROOT)
    assert result["blob_present"] is True
    assert len(result["blob_sha256"]) == 64
    if artifact_path.endswith(".json"):
        assert result["parse_error"] is None
        assert result["parsed"] is not None
    else:
        assert artifact_path.endswith(".md")


def test_the_ruby_cited_blob_hash_matches_the_hash_that_record_states():
    """T-7-06's provider-level enforcing check (D7-12, D7-14). The literal expected digest is
    asserted alongside the derived comparison, so a record that ever restated its own hash to
    match altered bytes still fails."""
    ruby = _MANIFEST_DATA["streams"]["ruby"]
    read = read_blob_at(
        ruby["commit"],
        ruby["artifacts"][0],
        repository_root=REPOSITORY_ROOT,
    )
    assert read["blob_present"] is True
    stated_sha256 = read["parsed"]["published_closure"]["raw_git_blob_sha256"]
    blob_oid = read["parsed"]["published_closure"]["blob_oid"]

    cited = read_object_bytes(blob_oid, repository_root=REPOSITORY_ROOT)
    assert cited["present"] is True
    assert cited["sha256"] == stated_sha256
    assert (
        cited["sha256"] == "cfd8b78daa134eec1b8e8ca9f1e8d4c96161c0ff6a8a91af418e077b6f75eb76"
    )


def test_a_stream_artifact_is_not_read_from_the_working_tree():
    """ADAPT-01's 'never from a working-tree file' is only checkable because these two paths
    genuinely are absent from the working tree -- confirmed here, not merely asserted in prose.
    T-7-32's enforcing check."""
    ruby = _MANIFEST_DATA["streams"]["ruby"]
    cpp3 = _MANIFEST_DATA["streams"]["cpp3"]

    for path in (ruby["artifacts"][0], cpp3["artifacts"][0]):
        assert not (REPOSITORY_ROOT / path).exists(), (
            f"{path} exists in the working tree; ADAPT-01's claim requires it be absent"
        )

    ruby_read = read_blob_at(ruby["commit"], ruby["artifacts"][0], repository_root=REPOSITORY_ROOT)
    assert ruby_read["blob_present"] is True
    cpp3_read = read_blob_at(cpp3["commit"], cpp3["artifacts"][0], repository_root=REPOSITORY_ROOT)
    assert cpp3_read["blob_present"] is True


def test_a_path_absent_at_the_pinned_commit_is_a_governed_absence_not_a_raise():
    """D-05: a missing path at a valid commit classifies, it never raises."""
    aa4 = _MANIFEST_DATA["streams"]["aa4"]
    result = read_blob_at(
        aa4["commit"],
        "schemas/this_path_does_not_exist_anywhere.json",
        repository_root=REPOSITORY_ROOT,
    )
    assert result["blob_present"] is False
    assert result["blob_sha256"] == ""
    assert result["parsed"] is None


# ---- 07-03 Task 2: CR-02 / CR-03: the allowlist bounds the verb; these bound the capability ----
#
# Each gate below carries a positive control asserting the attack it guards actually works against
# an unprotected git in this environment. Without that, a gate passes whenever the vector merely
# fails to reproduce -- an intention wearing a mitigation's name, the exact defect CLAUDE.md exists
# to refuse. A control that does not fire skips the test rather than passing it. `_decoy_repo` and
# `_marker_program` below copy `tests/test_aa4_git_object_provider.py`'s own helpers in shape, not
# a second throwaway-repository convention.


def _git(*args: str, cwd: Path) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *args], cwd=str(cwd), capture_output=True, check=True)


def _decoy_repo(tmp_path: Path, artifact_path: str, decoy_content: bytes) -> Path:
    """A throwaway repository carrying a deliberately wrong artifact at `artifact_path`.

    Located under pytest's `tmp_path`. Because `addopts = "--basetemp=.pytest-temp"` makes that
    path relative to rootdir, a decoy sits *inside* `REPOSITORY_ROOT` -- under the gitignored
    `.pytest-temp/`. What holds is the property that matters: a decoy is never a tracked path,
    never appears in `git status`, and the protected worktree is never a decoy's `repository_root`
    (T-1-11).
    """
    root = tmp_path / "decoy"
    full_path = root / artifact_path
    full_path.parent.mkdir(parents=True, exist_ok=True)
    full_path.write_bytes(decoy_content)
    _git("init", "-q", cwd=root)
    _git("config", "user.email", "decoy@example.invalid", cwd=root)
    _git("config", "user.name", "Decoy", cwd=root)
    _git("add", "-A", cwd=root)
    _git("commit", "-q", "-m", "decoy artifact", cwd=root)
    return root


def test_ambient_git_dir_cannot_redirect_the_stream_read(tmp_path, monkeypatch):
    """T-7-03. `GIT_DIR` outranks `-C`, so before the environment allowlist an ambient variable
    would let a decoy's own artifact bytes answer a read this provider believes is against
    `REPOSITORY_ROOT`. This is threat T-1-28's shape applied to this provider's own confinement.
    """
    aa4 = _MANIFEST_DATA["streams"]["aa4"]
    artifact_path = aa4["artifacts"][0]
    decoy_content = b'{"decoy": true, "artifact_id": "DECOY-NOT-THE-REAL-RECORD"}'
    decoy = _decoy_repo(tmp_path, artifact_path, decoy_content)

    baseline = read_blob_at(aa4["commit"], artifact_path, repository_root=REPOSITORY_ROOT)
    assert baseline["blob_present"] is True

    monkeypatch.setenv("GIT_DIR", str(decoy / ".git"))
    monkeypatch.setenv("GIT_WORK_TREE", str(decoy))

    control = subprocess.run(
        ["git", "show", f"HEAD:{artifact_path}"],
        cwd=str(REPOSITORY_ROOT),
        capture_output=True,
        check=False,
    )
    if control.returncode != 0 or control.stdout != decoy_content:
        pytest.skip("ambient GIT_DIR does not redirect an unscrubbed git here; gate unprovable")

    redirected = read_blob_at(aa4["commit"], artifact_path, repository_root=REPOSITORY_ROOT)

    assert redirected["blob_sha256"] == baseline["blob_sha256"]
    assert redirected["blob_sha256"] != hashlib.sha256(decoy_content).hexdigest()
    assert redirected["parsed"] == baseline["parsed"]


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
    """T-7-04. `core.fsmonitor` turns an allowlisted, read-only verb into a process launcher, and
    `GIT_CONFIG_COUNT`/`GIT_CONFIG_KEY_n` inject it from the environment alone -- no repository or
    file access needed. `UnsupportedGitVerbError` is never raised, because no refused verb is ever
    requested. Phase 2's equivalent gate is the one gate observed to skip once in four full-suite
    runs (warning W-1 in `.planning/STATE.md`); the skip is honest and announces itself, and this
    gate reproduces that behaviour deliberately rather than converting an unprovable attack into a
    silent pass.
    """
    aa4 = _MANIFEST_DATA["streams"]["aa4"]
    artifact_path = aa4["artifacts"][0]
    decoy = _decoy_repo(tmp_path, artifact_path, b'{"decoy": true}')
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

    result = read_blob_at(aa4["commit"], artifact_path, repository_root=decoy)

    assert not marker.exists(), (
        "an allowlisted read-only verb executed an injected program: the verb allowlist bounds "
        "the verb, not the capability"
    )
    # decoy is not REPOSITORY_ROOT, so this read is expected to fail confinement -- the point of
    # this gate is solely that the injected program never ran, not that the read succeeded.
    assert result["blob_present"] is False


def test_confinement_failure_yields_a_governed_read_never_a_payload(tmp_path):
    """T-7-05. The third control, behind the environment allowlist: the child git must agree its
    toplevel is the root this provider was constructed with. A redirected or unconfirmed
    repository must never yield a payload."""
    assert repository_root_confirmed(REPOSITORY_ROOT) is True
    assert repository_root_confirmed(tmp_path) is False

    aa4 = _MANIFEST_DATA["streams"]["aa4"]
    instance = StreamObjectSnapshotProvider(
        stream_id="aa4",
        commit=aa4["commit"],
        artifact_paths=tuple(aa4["artifacts"]),
        citations=(),
        repository_root=tmp_path,
    )
    snapshot = instance()

    assert snapshot["repository_root_confirmed"] is False
    assert snapshot["commit_resolution"]["provider_error"] == REPOSITORY_CONFINEMENT_FAILED
    for artifact_result in snapshot["artifacts"].values():
        assert artifact_result["blob_present"] is False
        assert artifact_result["provider_error"] == REPOSITORY_CONFINEMENT_FAILED
        assert artifact_result["parsed"] is None
