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

`_HAYES_ROOT`/`_EMS_ROOT` resolve from `__file__`, never from the process cwd (GC-WR-09) --
`test_the_repository_roots_resolve_from_this_file_not_the_process_cwd` proves it directly by
chdir'ing away first, mirroring the anti-pattern `test_demo0_source_classifier.py`'s own module
docstring already names.
"""

from __future__ import annotations

import os
import re
import subprocess
import time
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
    resolve_head_commit,
    resolve_latest_tag,
    resolve_repository_identity,
)

_HAYES_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
_EMS_ROOT: Final[Path] = (_HAYES_ROOT / "../ems").resolve()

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


def _argv_recorder(captured: list[list[str]], toplevel: Path | None = None):
    """A `subprocess.run` replacement that records the argv it was called with and returns a
    successful, empty `CompletedProcess` -- never a real subprocess, never a real git call.

    When `toplevel` is given, an argv containing both `rev-parse` and `--show-toplevel` gets that
    resolved path back as stdout instead of empty bytes, so `repository_root_confirmed` (and
    therefore `read_blob_bytes_at`, which is gated behind it) can be exercised under the recorder
    rather than always refusing before its own `cat-file` calls are ever built (WR-13)."""

    def _recorder(argv, **kwargs):
        captured.append(list(argv))
        if toplevel is not None and "rev-parse" in argv and "--show-toplevel" in argv:
            stdout = str(Path(toplevel).resolve()).encode()
            return subprocess.CompletedProcess(argv, 0, stdout=stdout, stderr=b"")
        return subprocess.CompletedProcess(argv, 0, stdout=b"", stderr=b"")

    return _recorder


def _scratch_repository(tmp_path: Path) -> Path:
    """Creates a throwaway git repository containing one committed file `f.txt`, created only
    under pytest's own `tmp_path` -- never `../ems`, never this repository. Setup uses
    `subprocess.run` directly, never through the reader under test: the reader's allowlist forbids
    write verbs by design, which is exactly the property these tests exist to prove.

    Sets `core.autocrlf=true` at the repository level. Measured on this machine: `git status`'s
    racy-index refresh (CR-01) is masked whenever the reader's own `GIT_CONFIG_NOSYSTEM=1` closes
    off this machine's `--system` gitconfig, which independently carries `core.autocrlf=true` --
    without an explicit *repository*-level `core.autocrlf`, `test_no_reader_call_writes_the_index_
    of_the_repository_it_reads` would pass vacuously on this machine regardless of whether
    `--no-optional-locks` is applied, because the symptom it exists to catch would never fire in
    the first place. `GIT_CONFIG_NOSYSTEM` correctly never reads repository-level config, so
    setting it here (rather than relying on ambient system config) reproduces the racy-refresh
    condition deterministically on any machine, system config notwithstanding."""
    root = tmp_path / "scratch"
    root.mkdir()
    subprocess.run(
        ["git", "-c", "init.defaultBranch=main", "init", str(root)],
        check=True,
        capture_output=True,
    )
    subprocess.run(
        ["git", "-C", str(root), "config", "core.autocrlf", "true"],
        check=True,
        capture_output=True,
    )
    write_config = [
        "-C",
        str(root),
        "-c",
        "user.name=scratch",
        "-c",
        "user.email=scratch@invalid",
        "-c",
        "core.hooksPath=",
    ]
    (root / "f.txt").write_text("scratch content\n", encoding="utf-8")
    subprocess.run(["git", *write_config, "add", "f.txt"], check=True, capture_output=True)
    subprocess.run(
        ["git", *write_config, "commit", "-m", "initial"], check=True, capture_output=True
    )
    return root


# ---------------------------------------------------------------------------------------------
# GC-WR-09: the repository roots resolve from this file, never the process cwd
# ---------------------------------------------------------------------------------------------


def test_the_repository_roots_resolve_from_this_file_not_the_process_cwd(monkeypatch, tmp_path):
    """GC-WR-09: `_HAYES_ROOT`/`_EMS_ROOT` predate `diff_base` and were still a bare current-
    directory literal and a bare `../ems` literal -- resolved against whatever directory pytest
    happened to be launched from, exactly the anti-pattern `test_demo0_source_classifier.py`'s own
    module docstring names. `monkeypatch.chdir(tmp_path)` proves the defect directly: on the
    unfixed module, the bare current-directory literal resolves to `tmp_path`, not this
    repository, so the first assertion below fails with a real `AssertionError` computed from the
    mismatched roots -- not a missing symbol."""
    monkeypatch.chdir(tmp_path)
    repository_root = Path(__file__).resolve().parents[1]

    assert _HAYES_ROOT.resolve() == repository_root
    assert _EMS_ROOT.resolve() == (repository_root / "../ems").resolve()
    assert resolve_head_commit(repository_root=_HAYES_ROOT)["provider_error"] is None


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
    assert env["GIT_OPTIONAL_LOCKS"] == "0"
    assert env["GIT_LITERAL_PATHSPECS"] == "1"
    assert env["LC_ALL"] == "C"
    _forced_keys = {
        "GIT_CONFIG_NOSYSTEM",
        "GIT_TERMINAL_PROMPT",
        "GIT_OPTIONAL_LOCKS",
        "GIT_LITERAL_PATHSPECS",
    }
    assert set(env) - _forced_keys <= ALLOWED_GIT_ENV_NAMES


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
    """WR-13: the plain (non-`toplevel`) recorder leaves `repository_root_confirmed` reading an
    empty stdout as False, so `read_blob_bytes_at` returns before either `cat-file` call is built.
    This test therefore uses `_argv_recorder(captured, toplevel=_EMS_ROOT)` -- only then do the
    `cat-file -e` and `cat-file blob` argvs actually get captured and are provable as fenced."""
    captured: list[list[str]] = []
    monkeypatch.setattr(reader.subprocess, "run", _argv_recorder(captured, toplevel=_EMS_ROOT))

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

    cat_file_calls = [argv for argv in path_calls if "cat-file" in argv]
    cat_file_exists_calls = [argv for argv in cat_file_calls if "-e" in argv]
    cat_file_blob_calls = [argv for argv in cat_file_calls if "blob" in argv]
    assert cat_file_exists_calls, "read_blob_bytes_at's 'cat-file -e' argv was never captured"
    assert cat_file_blob_calls, "read_blob_bytes_at's 'cat-file blob' argv was never captured"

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

    injected_cat_file_calls = [argv for argv in injected_calls if "cat-file" in argv]
    injected_cat_file_exists = [argv for argv in injected_cat_file_calls if "-e" in argv]
    injected_cat_file_blob = [argv for argv in injected_cat_file_calls if "blob" in argv]
    assert injected_cat_file_exists, "injected-path 'cat-file -e' argv was never captured"
    assert injected_cat_file_blob, "injected-path 'cat-file blob' argv was never captured"


def test_a_malformed_commit_name_never_reaches_the_argv(monkeypatch):
    def _fail_if_called(*args, **kwargs):
        pytest.fail("subprocess.run must not be invoked for a malformed commit name")

    monkeypatch.setattr(reader.subprocess, "run", _fail_if_called)

    result = read_blob_bytes_at("--upload-pack=x", "p", repository_root=_HAYES_ROOT)
    assert result is None


# ---------------------------------------------------------------------------------------------
# CR-01: `status` must never rewrite the index of the repository it reads
# ---------------------------------------------------------------------------------------------


def test_no_reader_call_writes_the_index_of_the_repository_it_reads(tmp_path):
    """CR-01: by default `git status` refreshes and rewrites `.git/index` when it finds stale stat
    data against unchanged content -- exactly what moving a tracked file's mtime forward without
    touching its bytes produces. Runs only against a scratch repository created under pytest's own
    `tmp_path`; never against `../ems` or this repository."""
    root = _scratch_repository(tmp_path)
    tracked_file = root / "f.txt"
    future = time.time() + 120
    os.utime(tracked_file, (future, future))

    index_path = root / ".git" / "index"
    before = index_path.read_bytes()

    resolve_dirty_paths(repository_root=root)
    path_git_state("f.txt", repository_root=root)

    after = index_path.read_bytes()
    assert after == before, "a reader call rewrote .git/index of the repository it reads"


def test_every_invocation_disables_optional_locks_before_the_verb(monkeypatch):
    """CR-01's argv-level and env-level control: `--no-optional-locks` must precede the verb in
    every argv `_run_git` builds, and `_git_env()` must force `GIT_OPTIONAL_LOCKS=0`."""
    captured: list[list[str]] = []
    monkeypatch.setattr(reader.subprocess, "run", _argv_recorder(captured))

    _run_git("status", "--porcelain", repository_root=_HAYES_ROOT)

    assert captured, "no subprocess call was recorded"
    argv = captured[0]
    lock_index = argv.index("--no-optional-locks")
    verb_index = argv.index("status")
    assert lock_index < verb_index

    assert _git_env()["GIT_OPTIONAL_LOCKS"] == "0"


# ---------------------------------------------------------------------------------------------
# WR-07: a glob or magic pathspec must never read as a tracked literal file
# ---------------------------------------------------------------------------------------------


def test_a_glob_or_magic_pathspec_never_reads_as_tracked(tmp_path):
    """After a bare `--`, `ls-files` still interprets glob and `:(magic)` pathspecs unless
    `GIT_LITERAL_PATHSPECS=1` is set. Neither `*.txt` nor `:(glob)**/f.txt` is a literal file that
    exists in the scratch repository, so neither may read as tracked."""
    root = _scratch_repository(tmp_path)

    glob_state = path_git_state("*.txt", repository_root=root)
    assert glob_state["tracked"] is False, (
        f"glob pathspec read as tracked despite no literal file named '*.txt': {glob_state}"
    )

    magic_state = path_git_state(":(glob)**/f.txt", repository_root=root)
    assert magic_state["tracked"] is False, (
        f"magic pathspec read as tracked despite no literal file so named: {magic_state}"
    )


# ---------------------------------------------------------------------------------------------
# WR-14 (locale half): git must run under the C locale regardless of the ambient locale
# ---------------------------------------------------------------------------------------------


def test_git_runs_under_the_c_locale_regardless_of_ambient_locale(monkeypatch):
    """Localized git stderr defeats `_NO_TAG_STDERR_MARKERS`'s English-language substring match,
    turning a legitimately tagless repository into a false `TAG_RESOLUTION_FAILED`."""
    monkeypatch.setenv("LC_ALL", "de_DE.UTF-8")
    monkeypatch.setenv("LANG", "de_DE.UTF-8")

    env = _git_env()

    assert env["LC_ALL"] == "C"


# ---------------------------------------------------------------------------------------------
# IN-05: a git timeout or missing binary must become a named provider_error, never an exception
# ---------------------------------------------------------------------------------------------


def test_a_timeout_or_missing_git_becomes_a_named_provider_error(monkeypatch):
    def _raise_timeout(argv, **kwargs):
        raise subprocess.TimeoutExpired(cmd=argv, timeout=reader.GIT_SUBPROCESS_TIMEOUT_SECONDS)

    monkeypatch.setattr(reader.subprocess, "run", _raise_timeout)
    rc, _out, _err = _run_git("rev-parse", "HEAD", repository_root=_HAYES_ROOT)
    assert rc != 0, "_run_git must not let TimeoutExpired escape"
    result = resolve_head_commit(repository_root=_HAYES_ROOT)
    assert result["provider_error"] == reader.COMMIT_RESOLUTION_FAILED

    def _raise_missing(argv, **kwargs):
        raise FileNotFoundError("git executable not found")

    monkeypatch.setattr(reader.subprocess, "run", _raise_missing)
    rc2, _out2, _err2 = _run_git("rev-parse", "HEAD", repository_root=_HAYES_ROOT)
    assert rc2 != 0, "_run_git must not let FileNotFoundError escape"
    result2 = resolve_head_commit(repository_root=_HAYES_ROOT)
    assert result2["provider_error"] == reader.COMMIT_RESOLUTION_FAILED


def test_a_value_error_from_the_subprocess_layer_becomes_a_named_provider_error(monkeypatch):
    """GC-IN-01: `_run_git`'s except tuple caught only `(TimeoutExpired, OSError)` -- a
    `ValueError` (measured: `path_git_state` raised `ValueError: embedded null character` on a
    NUL byte) escaped both `_run_git` and every resolver built on it. `subprocess.run` is
    monkeypatched to raise `ValueError` directly here, proving the containment at `_run_git`'s
    own boundary independent of what triggers it."""

    def _raise_value_error(argv, **kwargs):
        raise ValueError("synthetic")

    monkeypatch.setattr(reader.subprocess, "run", _raise_value_error)
    rc, _out, err = _run_git("rev-parse", "HEAD", repository_root=_HAYES_ROOT)
    assert rc == 128, "_run_git must not let ValueError escape"
    assert "ValueError" in err

    result = resolve_head_commit(repository_root=_HAYES_ROOT)
    assert result["provider_error"] == reader.COMMIT_RESOLUTION_FAILED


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
        line for line in result["dirty_paths"] if not reader.is_scratch_porcelain_entry(line)
    )
    assert len(recomputed) == result["dirty_path_count_filtered"]
    assert result["dirty_path_count_unit"] == reader.DIRTY_PATH_COUNT_UNIT


# ---------------------------------------------------------------------------------------------
# WR-05: a failed resolution must emit None, never a measured-looking default
# ---------------------------------------------------------------------------------------------


def test_a_failed_resolution_emits_none_not_a_measured_default(monkeypatch):
    """A `0` dirty-path count or a `False` drift flag reads as "measured clean" / "measured no
    drift" -- indistinguishable from an actual clean, no-drift result. Both must instead read
    `None` ("never measured") whenever the underlying resolution failed."""

    def _fail_run_git(verb, *args, repository_root):
        return 1, b"", "boom"

    monkeypatch.setattr(reader, "_run_git", _fail_run_git)
    dirty = resolve_dirty_paths(repository_root=_HAYES_ROOT)
    assert dirty["dirty_path_count_raw"] is None
    assert dirty["dirty_path_count_filtered"] is None
    assert dirty["provider_error"] == reader.STATUS_RESOLUTION_FAILED
    monkeypatch.undo()

    def _failing_head_commit(*, repository_root):
        return {"commit": None, "provider_error": reader.COMMIT_RESOLUTION_FAILED}

    monkeypatch.setattr(reader, "resolve_head_commit", _failing_head_commit)
    identity = resolve_repository_identity(
        repository_root=_HAYES_ROOT, recorded_pin=RECORDED_EMS_PIN
    )
    assert identity["commit_drift_from_pin"] is None


def test_every_sub_resolver_error_is_recorded(monkeypatch):
    """`resolve_repository_identity` previously kept only the FIRST sub-resolver's
    `provider_error`, masking every later failure. Both the branch and the tag resolver are
    monkeypatched to fail here so a single-error implementation is caught."""

    def _failing_branch(*, repository_root):
        return {"branch": None, "provider_error": reader.BRANCH_RESOLUTION_FAILED}

    def _failing_tag(*, repository_root):
        return {
            "latest_tag": None,
            "tag_command": reader._TAG_COMMAND,
            "provider_error": reader.TAG_RESOLUTION_FAILED,
        }

    monkeypatch.setattr(reader, "resolve_branch", _failing_branch)
    monkeypatch.setattr(reader, "resolve_latest_tag", _failing_tag)

    identity = resolve_repository_identity(
        repository_root=_HAYES_ROOT, recorded_pin=RECORDED_EMS_PIN
    )
    assert reader.BRANCH_RESOLUTION_FAILED in identity["provider_error"]
    assert reader.TAG_RESOLUTION_FAILED in identity["provider_error"]


# ---------------------------------------------------------------------------------------------
# WR-06: the dirty count must ignore repository untracked-file configuration
# ---------------------------------------------------------------------------------------------


def test_the_dirty_count_ignores_repository_untracked_file_configuration(tmp_path, monkeypatch):
    root = _scratch_repository(tmp_path)
    subprocess.run(
        ["git", "-C", str(root), "config", "status.showUntrackedFiles", "no"],
        check=True,
        capture_output=True,
    )
    (root / "untracked.txt").write_text("new\n", encoding="utf-8")

    captured: list[list[str]] = []
    real_run = subprocess.run

    def _spy(argv, **kwargs):
        captured.append(list(argv))
        return real_run(argv, **kwargs)

    monkeypatch.setattr(reader.subprocess, "run", _spy)

    result = resolve_dirty_paths(repository_root=root)

    assert result["dirty_path_count_raw"] == 1, (
        f"status.showUntrackedFiles=no suppressed the untracked entry: {result}"
    )
    assert result["dirty_path_count_unit"] == reader.DIRTY_PATH_COUNT_UNIT

    status_calls = [argv for argv in captured if "status" in argv]
    assert status_calls, "no status argv was recorded"
    argv = status_calls[0]
    assert "--untracked-files=normal" in argv
    assert "--ignore-submodules=none" in argv


# ---------------------------------------------------------------------------------------------
# WR-07 (directories) / WR-08: path_git_state confinement and directory refusal
# ---------------------------------------------------------------------------------------------


def test_a_directory_path_is_refused_before_any_git_call(monkeypatch, tmp_path):
    root = _scratch_repository(tmp_path)
    (root / "subdir").mkdir()

    captured: list[list[str]] = []
    monkeypatch.setattr(reader.subprocess, "run", _argv_recorder(captured, toplevel=root))

    result = path_git_state("subdir", repository_root=root)

    assert result["provider_error"] == reader.PATH_IS_DIRECTORY
    assert result["tracked"] is None
    assert result["modified"] is None
    assert result["ignored"] is None
    for verb in ("ls-files", "status", "check-ignore"):
        assert not any(verb in argv for argv in captured), (
            f"{verb} argv recorded for a directory path: {captured}"
        )


def test_path_git_state_refuses_an_unconfirmed_root_or_a_non_relative_path(monkeypatch, tmp_path):
    other_root = tmp_path / "elsewhere"
    other_root.mkdir()
    captured: list[list[str]] = []
    monkeypatch.setattr(reader.subprocess, "run", _argv_recorder(captured, toplevel=other_root))

    result = path_git_state("f.txt", repository_root=_HAYES_ROOT)
    assert result["provider_error"] == reader.REPOSITORY_CONFINEMENT_FAILED
    for verb in ("ls-files", "status", "check-ignore"):
        assert not any(verb in argv for argv in captured), (
            f"{verb} argv recorded despite an unconfirmed repository root: {captured}"
        )

    def _fail_if_called(*args, **kwargs):
        pytest.fail("subprocess.run must not be invoked for a non-repository-relative path")

    monkeypatch.setattr(reader.subprocess, "run", _fail_if_called)

    for bad_path in ("/etc/passwd", "../secrets.txt", "a\\..\\b", ""):
        result = path_git_state(bad_path, repository_root=_HAYES_ROOT)
        assert result["provider_error"] == reader.PATH_NOT_REPOSITORY_RELATIVE, (
            f"{bad_path!r} was not refused as PATH_NOT_REPOSITORY_RELATIVE: {result}"
        )


# ---------------------------------------------------------------------------------------------
# GC-IN-01 / GC-WR-02: a NUL byte is a named refusal, and path_git_state echoes its path
# ---------------------------------------------------------------------------------------------


def test_a_nul_byte_in_a_path_is_a_named_refusal_not_an_exception(tmp_path):
    """GC-IN-01: `_path_is_repository_relative` did not reject control characters, so a NUL byte
    reached the git subprocess layer, which raises `ValueError: embedded null character` before
    the child process is even spawned (measured). Both `path_git_state` and `read_blob_bytes_at`
    must contain that raise, never let it escape."""
    root = _scratch_repository(tmp_path)
    head = resolve_head_commit(repository_root=root)["commit"]
    assert head is not None

    state = path_git_state("a\x00b", repository_root=root)
    assert state["provider_error"] == reader.PATH_NOT_REPOSITORY_RELATIVE

    blob = read_blob_bytes_at(head, "a\x00b", repository_root=root)
    assert blob is None


def test_path_git_state_echoes_the_path_it_measured(tmp_path):
    """GC-WR-02 prerequisite: the future classifier-binding fix needs a git state that names the
    path it describes, so a consumer can bind a git state to its path. Every return -- a clean
    tracked read, a refused non-relative path, and a refused directory -- must echo the exact
    argument given."""
    root = _scratch_repository(tmp_path)
    (root / "subdir").mkdir()

    tracked = path_git_state("f.txt", repository_root=root)
    assert tracked.get("path") == "f.txt"
    assert tracked["provider_error"] is None

    refused = path_git_state("../x", repository_root=root)
    assert refused.get("path") == "../x"
    assert refused["provider_error"] == reader.PATH_NOT_REPOSITORY_RELATIVE

    directory = path_git_state("subdir", repository_root=root)
    assert directory.get("path") == "subdir"
    assert directory["provider_error"] == reader.PATH_IS_DIRECTORY


# ---------------------------------------------------------------------------------------------
# IN-03: the scratch filter matches only a leading `.pytest*` path segment
# ---------------------------------------------------------------------------------------------


def test_the_scratch_filter_matches_only_a_leading_pytest_segment():
    assert reader.is_scratch_porcelain_entry("?? .pytest-temp/") is True
    assert reader.is_scratch_porcelain_entry("R  old.txt -> .pytest_cache/x") is True
    assert reader.is_scratch_porcelain_entry("?? src/foo.pytest.py") is False
    assert reader.is_scratch_porcelain_entry("?? docs/.pytest-notes.md") is False
