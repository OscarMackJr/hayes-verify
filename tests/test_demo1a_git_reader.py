"""Capability-control gates for the Phase 20 four-verb git reader (D20-14, D20-17).

`src/hayes_verify/demo1a_git_reader.py` already exists when this file is written (Task 1 of this
plan); every test here proves a control the module's own docstring claims actually fires, rather
than reading as a description of intent -- this repository's own CLAUDE.md rule ("a mitigation
must name what enforces it"). Every test that monkeypatches `subprocess.run` does so to a
recording or failing sentinel, so the ordering claim ("the verb is checked *before* the argv is
built") is falsifiable rather than a reading of the source.

No test in this file runs a write-shaped git verb against this repository or any other. The two
cross-checks that do reach real git -- the tree walk against `ls-tree -r`, and the ancestry pair --
are read-only, carry `--no-optional-locks`, and are run from test code rather than through the
reader, which is the point: a reader that agreed with itself would prove nothing. Test code may
use a verb the reader's allowlist forbids (D20-17 permits exactly this, and the Phase 19
byte-unchanged tests already shell out to read-only git the same way).

Threat-model coverage: T-20-01 (the allowlist is not widened), T-20-02 (a forbidden verb never
reaches `subprocess.run`), T-20-03 (the environment rebuild and the config-override completeness),
T-20-04 (argument injection, and a ref name read where an object name belongs).

`_HAYES_ROOT` resolves from `__file__`, never from the process cwd (the GC-WR-09 anti-pattern).
"""

from __future__ import annotations

import subprocess
from pathlib import Path
from typing import Final

import pytest

from hayes_verify import demo1a_git_reader as reader
from hayes_verify.demo1a_git_reader import (
    ALLOWED_GIT_ENV_NAMES,
    ALLOWED_GIT_VERBS,
    GIT_CONFIG_OVERRIDES,
    GitReadError,
    MalformedObjectNameError,
    TreeEntry,
    UnsupportedGitVerbError,
    _git_env,
    _run_git,
    is_ancestor,
    merge_base,
    parse_raw_tree,
    read_blob_bytes,
    read_commit,
    repository_root_confirmed,
    resolve_ref,
    walk_blobs,
)

_HAYES_ROOT: Final[Path] = Path(__file__).resolve().parents[1]

# The two pinned commits, spelled here as literals rather than imported from the builder: a shared
# reference would let a single edit move both the reader's tests and the record together.
ORIGIN_MAIN_COMMIT: Final[str] = "ee9aa255451591e1e64c611b2ffbcb6e60e43ede"
MERGE_BASE_COMMIT: Final[str] = "c10105fd7f86c09882089fe1b98e28a910d6f544"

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
        "switch",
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
        "update-ref",
    }
)

# Every verb Phase 20 must never execute. `ls-tree` is here because the raw `cat-file tree` walk
# replaces it; the blob-hashing verb is here because D20-17 keeps it out of shipped code.
_FORBIDDEN_VERBS: Final[tuple[str, ...]] = (
    "fetch",
    "checkout",
    "merge",
    "cherry-pick",
    "push",
    "switch",
    "reset",
    "ls-tree",
    "hash-object",
    "reflog",
    "update-ref",
    "status",
)

_FIRST_BLOB_ID: Final[str] = "11" * 20
_SECOND_TREE_ID: Final[str] = "22" * 20
_SYNTHETIC_TREE: Final[bytes] = (
    b"100644 file.txt\x00"
    + bytes.fromhex(_FIRST_BLOB_ID)
    + b"40000 dir\x00"
    + bytes.fromhex(_SECOND_TREE_ID)
)


def _argv_recorder(captured: list[list[str]], envs: list[dict] | None = None):
    """A `subprocess.run` replacement that records the argv (and, optionally, the environment) it
    was called with and returns a successful, empty `CompletedProcess` -- never a real subprocess,
    never a real git call."""

    def _recorder(argv, **kwargs):
        captured.append(list(argv))
        if envs is not None:
            envs.append(dict(kwargs.get("env") or {}))
        return subprocess.CompletedProcess(argv, 0, stdout=b"", stderr=b"")

    return _recorder


def _git_bytes(args: list[str]) -> bytes:
    """Read-only git, run from test code rather than through the reader under test."""
    return subprocess.run(
        ["git", "--no-optional-locks", "-C", str(_HAYES_ROOT), *args],
        capture_output=True,
        check=True,
    ).stdout


# ---------------------------------------------------------------------------------------------
# T-20-01: the verb allowlist
# ---------------------------------------------------------------------------------------------


def test_the_allowlist_is_exactly_the_four_declared_verbs() -> None:
    """Set equality against a literal, never containment, plus disjointness from a locally
    declared write-verb set. D20-14 and D20-17 both pin this `==`."""
    assert ALLOWED_GIT_VERBS == frozenset({"cat-file", "rev-parse", "for-each-ref", "merge-base"})
    assert ALLOWED_GIT_VERBS.isdisjoint(_WRITE_VERBS)


# ---------------------------------------------------------------------------------------------
# T-20-02: a forbidden verb never reaches subprocess.run
# ---------------------------------------------------------------------------------------------


@pytest.mark.parametrize("verb", _FORBIDDEN_VERBS)
def test_a_forbidden_verb_raises_before_any_subprocess_call(verb: str, monkeypatch) -> None:
    """The monkeypatched sentinel is what makes the ordering claim falsifiable: if the allowlist
    were checked after the argv were built, this would fail by calling the sentinel."""

    def _fail_if_called(*args, **kwargs):
        pytest.fail(f"subprocess.run must not be invoked for the refused verb {verb!r}")

    monkeypatch.setattr(reader.subprocess, "run", _fail_if_called)

    with pytest.raises(UnsupportedGitVerbError):
        _run_git(verb, repository_root=_HAYES_ROOT)


# ---------------------------------------------------------------------------------------------
# T-20-03: the environment rebuild and the config overrides
# ---------------------------------------------------------------------------------------------


def test_the_git_environment_is_rebuilt_from_the_allowlist_not_filtered_from_ambient(
    monkeypatch,
) -> None:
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
    assert env["LC_ALL"] == "C"
    forced = {"GIT_CONFIG_NOSYSTEM", "GIT_TERMINAL_PROMPT", "GIT_OPTIONAL_LOCKS"}
    assert set(env) - forced <= ALLOWED_GIT_ENV_NAMES

    # And the same rebuilt environment is what actually reaches subprocess.run.
    captured: list[list[str]] = []
    envs: list[dict] = []
    monkeypatch.setattr(reader.subprocess, "run", _argv_recorder(captured, envs))
    _run_git("cat-file", "-t", ORIGIN_MAIN_COMMIT, repository_root=_HAYES_ROOT)
    assert envs, "no subprocess call was recorded"
    assert "GIT_DIR" not in envs[0]
    assert "GIT_WORK_TREE" not in envs[0]


def test_every_invocation_carries_the_config_overrides_and_disables_optional_locks_before_the_verb(
    monkeypatch,
) -> None:
    """CR-01 and CR-03 together: `--no-optional-locks` and all seven `-c` overrides must precede
    the verb, or an allowlisted read-only verb can still write an index or execute a program."""
    captured: list[list[str]] = []
    monkeypatch.setattr(reader.subprocess, "run", _argv_recorder(captured))

    _run_git("cat-file", "-t", ORIGIN_MAIN_COMMIT, repository_root=_HAYES_ROOT)

    assert captured, "no subprocess call was recorded"
    argv = captured[0]
    verb_index = argv.index("cat-file")
    assert argv.index("--no-optional-locks") < verb_index
    assert len(GIT_CONFIG_OVERRIDES) == 7
    for override in GIT_CONFIG_OVERRIDES:
        override_index = argv.index(override)
        assert argv[override_index - 1] == "-c"
        assert override_index < verb_index


# ---------------------------------------------------------------------------------------------
# T-20-04: argument injection, and a ref name where an object name belongs
# ---------------------------------------------------------------------------------------------


@pytest.mark.parametrize(
    "candidate",
    [
        "--upload-pack=touch-pwned",
        "ee9aa25545",
        "HEAD",
        "origin/main",
        f"{ORIGIN_MAIN_COMMIT}:src/hayes_verify/aa4_live_evaluator.py",
        ORIGIN_MAIN_COMMIT.upper(),
        f"{ORIGIN_MAIN_COMMIT}\n",
        "",
    ],
)
def test_a_malformed_object_name_never_reaches_the_argv(candidate: str, monkeypatch) -> None:
    """A short SHA, a leading-dash string, `HEAD`, `origin/main` and a `commit:path` string are
    each refused before any argv is built. The short-SHA case is D20-13's: an abbreviated name is
    not an immutable address, so this reader is stricter than the module it copies."""

    def _fail_if_called(*args, **kwargs):
        pytest.fail(f"subprocess.run must not be invoked for the malformed name {candidate!r}")

    monkeypatch.setattr(reader.subprocess, "run", _fail_if_called)

    with pytest.raises(MalformedObjectNameError):
        read_commit(candidate, repository_root=_HAYES_ROOT)
    with pytest.raises(MalformedObjectNameError):
        read_blob_bytes(candidate, repository_root=_HAYES_ROOT)
    with pytest.raises(MalformedObjectNameError):
        is_ancestor(candidate, ORIGIN_MAIN_COMMIT, repository_root=_HAYES_ROOT)
    with pytest.raises(MalformedObjectNameError):
        merge_base(ORIGIN_MAIN_COMMIT, candidate, repository_root=_HAYES_ROOT)


@pytest.mark.parametrize(
    "refname",
    ["origin/main", "HEAD", "main", "-refs/heads/x", "refs/heads/x\nrefs/heads/y", ""],
)
def test_a_refname_outside_the_refs_namespace_never_reaches_the_argv(
    refname: str, monkeypatch
) -> None:
    def _fail_if_called(*args, **kwargs):
        pytest.fail(f"subprocess.run must not be invoked for the refname {refname!r}")

    monkeypatch.setattr(reader.subprocess, "run", _fail_if_called)

    with pytest.raises(MalformedObjectNameError):
        resolve_ref(refname, repository_root=_HAYES_ROOT)


# ---------------------------------------------------------------------------------------------
# The raw tree parser that stands in for the un-admitted recursive listing verb
# ---------------------------------------------------------------------------------------------


def test_the_raw_tree_parser_reads_modes_names_and_object_ids() -> None:
    assert parse_raw_tree(_SYNTHETIC_TREE) == (
        TreeEntry(mode="100644", name="file.txt", object_id=_FIRST_BLOB_ID),
        TreeEntry(mode="40000", name="dir", object_id=_SECOND_TREE_ID),
    )


def test_the_raw_tree_parser_refuses_a_truncated_buffer() -> None:
    """A silent partial parse would drop paths out of the population with no count moving, which
    is precisely the failure the pinned 289 exists to catch."""
    with pytest.raises(GitReadError):
        parse_raw_tree(_SYNTHETIC_TREE[:-3])
    with pytest.raises(GitReadError):
        parse_raw_tree(b"100644 file.txt")


def test_the_tree_walk_agrees_with_git_ls_tree_at_the_origin_commit() -> None:
    """The reader builds its walk from `cat-file` alone. This compares that walk against the
    recursive listing verb the reader is not allowed to use, run from test code."""
    expected: dict[str, tuple[str, str]] = {}
    for record in _git_bytes(["ls-tree", "-r", "-z", ORIGIN_MAIN_COMMIT]).split(b"\x00"):
        if not record:
            continue
        meta, raw_path = record.split(b"\t", 1)
        mode, _object_type, object_id = meta.decode("utf-8").split()
        expected[raw_path.decode("utf-8")] = (mode, object_id)

    assert expected, "the ls-tree cross-check produced no rows"
    assert walk_blobs(ORIGIN_MAIN_COMMIT, repository_root=_HAYES_ROOT) == expected


def test_read_commit_reports_the_committer_epoch() -> None:
    """T-26-112 (plan 26-11): `read_commit` parses the committer instant out of the commit object
    it already reads, cross-checked against a read-only `git log -1 --format=%ct` run from test
    code rather than through the reader under test."""
    expected = int(_git_bytes(["log", "-1", "--format=%ct", ORIGIN_MAIN_COMMIT]).strip())
    commit = read_commit(ORIGIN_MAIN_COMMIT, repository_root=_HAYES_ROOT)
    assert commit["committer_epoch"] == expected


def test_is_ancestor_distinguishes_true_false_and_error(monkeypatch) -> None:
    assert is_ancestor(MERGE_BASE_COMMIT, ORIGIN_MAIN_COMMIT, repository_root=_HAYES_ROOT) is True
    assert is_ancestor(ORIGIN_MAIN_COMMIT, MERGE_BASE_COMMIT, repository_root=_HAYES_ROOT) is False

    def _return_128(argv, **kwargs):
        return subprocess.CompletedProcess(argv, 128, stdout=b"", stderr=b"bad object")

    monkeypatch.setattr(reader.subprocess, "run", _return_128)
    with pytest.raises(GitReadError):
        is_ancestor(MERGE_BASE_COMMIT, ORIGIN_MAIN_COMMIT, repository_root=_HAYES_ROOT)


# ---------------------------------------------------------------------------------------------
# CR-01, U-01: the repository-root confinement control, and the declared-control audit
# ---------------------------------------------------------------------------------------------


def test_the_repository_root_confinement_check_refuses_a_foreign_root(tmp_path: Path) -> None:
    """The control both copy sources carry and this module has never had a test for:
    `repository_root_confirmed` is True only when the given root is git's own reported toplevel --
    False for a subdirectory of it, and False for a `tmp_path` (which the fixed `--basetemp` places
    inside this same repository, so this is a within-repository foreign root, not an out-of-repo
    one)."""
    assert repository_root_confirmed(repository_root=_HAYES_ROOT) is True
    assert repository_root_confirmed(repository_root=_HAYES_ROOT / "schemas") is False
    assert repository_root_confirmed(repository_root=tmp_path) is False


def test_every_declared_capability_control_names_a_gate_that_exists() -> None:
    """`CAPABILITY_CONTROL_GATES` cites three `(control, gate)` pairs. Every control must be a real
    attribute of `demo1a_git_reader`, and every gate must be a real top-level test `def` in this
    file, parsed with `ast` rather than by substring search -- the `ADOPTION_ENFORCING_TESTS` /
    `test_every_named_enforcing_test_is_defined_in_this_file` precedent in
    `demo1a_adoption_manifest.py`. The tuple is compared by `==` against the three declared control
    names, so a control quietly dropped from the declaration fails here rather than disappearing."""
    import ast as ast_module

    own = Path(__file__).resolve()
    tree = ast_module.parse(own.read_text(encoding="utf-8"))
    defined = {node.name for node in tree.body if isinstance(node, ast_module.FunctionDef)}

    gates = reader.CAPABILITY_CONTROL_GATES
    control_names = tuple(control for control, _gate in gates)
    assert control_names == (
        "ALLOWED_GIT_ENV_NAMES",
        "GIT_CONFIG_OVERRIDES",
        "repository_root_confirmed",
    )
    for control, gate in gates:
        assert hasattr(reader, control), (control, gate)
        assert gate in defined, (control, gate)
