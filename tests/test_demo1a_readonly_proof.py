"""The three read-only evidence layers, live and observed going red (Phase 20 plan 20-03, RECON-02).

Every layer here ships with a control that has been **seen** failing. A layer that has only ever
been observed green proves nothing about a green result, which is the whole reason this phase
exists: Phase 1 shipped three mitigations whose enforcing gate was never written, and all three
invariants held anyway, so nothing failed and nothing noticed.

**Live pins.** The merge base, the origin-only count, the ref value and its newest reflog entry
were measured from committed objects and reflog files and pre-registered in `20-03-PLAN.md` before
this file existed. A test that disagrees with a pin reports a defect in the walk, or a ref that
genuinely moved -- never a reason to edit the pin. D20-13's rule applies: a later, legitimately
authorised fetch supersedes the ref pin by a dated record, never by a silent re-pin.

**No git write verb ever touches this repository.** The RED controls that need history written
build a throwaway repository under `tmp_path` with plumbing only (`mktree`, `commit-tree`,
`update-ref`, `symbolic-ref`, `config`). `_throwaway_git` asserts the target is neither this
repository's root nor outside the test's own `tmp_path`, both before `subprocess.run` is reached,
and `test_the_throwaway_git_helper_refuses_this_repository_root` is the proof that the refusal
fires. No checkout, merge, cherry-pick, switch, reset, clean or stash verb is used anywhere here,
even in the throwaway.

**Those path assertions are necessary and provably not sufficient, so the child's environment is
rebuilt too.** `GIT_DIR` in the environment outranks `-C`, so an ambient one sends a write at the
repository it names whatever directory argument the helper passes -- a path-shaped assertion
cannot see an environment-borne redirection at all. `_allowlisted_git_env` therefore rebuilds the
child environment from `demo1a_git_reader.ALLOWED_GIT_ENV_NAMES`, in the shape of that module's
own `_git_env`, rather than filtering the ambient one, and
`test_the_throwaway_helper_rebuilds_its_environment` plants a `GIT_DIR` to prove the rebuild
drops it.

**Synthetic reflog lines carry a synthetic identity.** The parser under test never returns an
identity field, so the name and email in `_reflog_line` exist only to make the line shaped like a
real one.

Reproduction (never a bare interpreter, T-1-28 -- a sibling worktree shadows `hayes_verify` on the
system interpreter):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1a_readonly_proof.py
"""

from __future__ import annotations

import ast
import copy
import json
import os
import subprocess
from pathlib import Path
from typing import Final

import pytest
import test_aa4_launcher_purity as purity
from jsonschema import Draft202012Validator
from test_demo0_summary import assert_reach_only_sanctioned_subprocess_readers

from hayes_verify import demo1a_readonly_proof as p
from hayes_verify import demo1a_reconciliation as recon
from hayes_verify.demo1a_git_reader import ALLOWED_GIT_ENV_NAMES, resolve_git_dirs

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
PROOF_SOURCE: Final[Path] = REPO_ROOT / "src" / "hayes_verify" / "demo1a_readonly_proof.py"

ORIGIN_MAIN_COMMIT: Final[str] = "ee9aa255451591e1e64c611b2ffbcb6e60e43ede"
MERGE_BASE_COMMIT: Final[str] = "c10105fd7f86c09882089fe1b98e28a910d6f544"
PINNED_ORIGIN_ONLY_COUNT: Final[int] = 83

SANCTIONED_SUBPROCESS_READERS: Final[frozenset[str]] = frozenset(
    {"hayes_verify.demo1a_git_reader"}
)

# Object names that are structurally valid but belong to no object in any repository here, so a
# synthetic reflog line can name a commit without naming a real one.
_ZERO_SHA: Final[str] = "0" * 40
_LOCAL_A: Final[str] = "1" * 40
_LOCAL_B: Final[str] = "2" * 40
_BEYOND_THE_MERGE_BASE: Final[str] = "3" * 40

_SYNTHETIC_IDENTITY: Final[str] = "Synthetic Reflog <synthetic@example.invalid>"

# R2-CR-01 (28-REVIEW-2.md): the two roots `_protected_root_refusal` refuses whatever `tmp_path` a
# caller hands a throwaway helper, and the one subtree of this repository a throwaway may live in
# (pyproject's `--basetemp=.pytest-temp`, resolved against the repository root pytest runs from).
_PROTECTED_EMS_ROOT: Final[Path] = REPO_ROOT.parent / "ems"
_PYTEST_BASETEMP: Final[Path] = REPO_ROOT / ".pytest-temp"

# R3-CR-01 (28-REVIEW-3.md): the git argument and environment shapes `_git_argument_refusal`
# refuses, because each can send a throwaway git command, or its output, somewhere other than the
# throwaway target. Measured against every existing `_throwaway_git` call site on 2026-09-28: none
# spells any of them.
_REFUSED_GIT_OPTION_PREFIXES: Final[tuple[str, ...]] = (
    "-C",
    "--git-dir",
    "--work-tree",
    "--exec-path",
    "--config-env",
    "--separate-git-dir",
    "--template",
    "--output",
    "-o",
)
_REFUSED_GIT_CONFIG_KEYS: Final[frozenset[str]] = frozenset({"core.worktree", "core.hookspath"})
_REFUSED_GIT_CONFIG_KEY_PREFIXES: Final[tuple[str, ...]] = ("include.", "includeif.")
_REDIRECTING_GIT_ENV_NAMES: Final[frozenset[str]] = frozenset(
    {"GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_OBJECT_DIRECTORY", "GIT_COMMON_DIR"}
)
_PATH_TAKING_GIT_VERBS: Final[frozenset[str]] = frozenset({"init", "clone"})


# ---------------------------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------------------------


def _git_text(args: list[str]) -> str:
    """Read-only git run from test code against this repository, so the cross-checks below are an
    independent measurement rather than a restatement of the module under test.

    The environment is rebuilt by `_allowlisted_git_env` for the same reason `_throwaway_git`'s is:
    `GIT_DIR` outranks `-C`, so an ambient one would point this measurement at another repository.
    `test_the_repository_read_helper_ignores_a_planted_git_dir` is the proof."""
    completed = subprocess.run(
        ["git", "--no-optional-locks", "-C", str(REPO_ROOT), *args],
        capture_output=True,
        check=True,
        env=_allowlisted_git_env(),
    )
    return completed.stdout.decode("utf-8", errors="replace").strip()


def _allowlisted_git_env() -> dict[str, str]:
    """The throwaway child git's entire environment, rebuilt from `ALLOWED_GIT_ENV_NAMES` rather
    than inherited and filtered -- the shape `demo1a_git_reader._git_env` uses, applied to
    test-side git.

    A rebuild, not a filter: a name absent from the allowlist cannot survive it, so `GIT_DIR`,
    `GIT_WORK_TREE` and `GIT_INDEX_FILE` are dropped by construction rather than by remembering to
    name them. `GIT_OPTIONAL_LOCKS` is deliberately **not** forced here -- the reader forces it
    because it must never write, while this helper writes on purpose inside its sandbox.
    """
    env = {name: value for name, value in os.environ.items() if name in ALLOWED_GIT_ENV_NAMES}
    env["GIT_CONFIG_NOSYSTEM"] = "1"
    env["GIT_TERMINAL_PROMPT"] = "0"
    env["LC_ALL"] = "C"
    return env


def _protected_roots() -> tuple[Path, Path, Path]:
    """R3-CR-02 (28-REVIEW-3.md): `(EMS root, this repository's root, its pytest basetemp)`,
    recomputed from this file's own location at call time, so the refusals never rely on a module
    constant alone. Refuses when `_PROTECTED_EMS_ROOT`, `REPO_ROOT` or `_PYTEST_BASETEMP` no
    longer equals its recomputed value, so rebinding one of them cannot move what is protected.
    Pure: reads the file system, never writes it."""
    repo_root = Path(__file__).resolve().parents[1]
    recomputed = (
        (repo_root.parent / "ems").resolve(),
        repo_root,
        (repo_root / ".pytest-temp").resolve(),
    )
    pinned = (_PROTECTED_EMS_ROOT.resolve(), REPO_ROOT.resolve(), _PYTEST_BASETEMP.resolve())
    assert pinned == recomputed, (
        f"refusing a throwaway git target: a protected-root constant was rebound (R3-CR-02): "
        f"{pinned} != {recomputed}"
    )
    return recomputed


def _protected_root_refusal(repo: Path, git_args: tuple[str, ...] | None = None) -> None:
    """R2-CR-01 (28-REVIEW-2.md): refuse a throwaway target by where it is, never by where the
    caller's `tmp_path` is, so no routing of `tmp_path` can aim a throwaway helper at either root.

    Refused: the EMS root or anything inside it; this repository's root or anything inside it
    other than under its own pytest basetemp; and any ancestor of either root. With `git_args`,
    a command other than `init` is also refused unless the target is itself a repository root
    (carries `.git`), because git discovery walks up from a plain directory under the basetemp
    into this repository's own `.git`. R3-IN-03 (28-REVIEW-3.md): that `.git` must be a
    directory; a `.git` file is a `gitdir:` redirect to wherever it names. Pure: reads the file
    system, never writes it."""
    resolved = Path(repo).resolve()
    ems_root, repo_root, basetemp = _protected_roots()
    assert not resolved.is_relative_to(ems_root), (
        f"refusing a throwaway git target inside the EMS root (R2-CR-01): {resolved}"
    )
    assert not (
        resolved.is_relative_to(repo_root) and not resolved.is_relative_to(basetemp)
    ), f"refusing a throwaway git target inside this repository (R2-CR-01): {resolved}"
    assert not (ems_root.is_relative_to(resolved) or repo_root.is_relative_to(resolved)), (
        f"refusing a throwaway git target that contains a protected root (R2-CR-01): {resolved}"
    )
    if git_args is None:
        return
    remaining = list(git_args)
    while len(remaining) >= 2 and remaining[0] == "-c":
        remaining = remaining[2:]
    is_init = bool(remaining) and remaining[0] == "init"
    assert is_init or (resolved / ".git").is_dir(), (
        f"refusing git {tuple(git_args[:2])!r} at a target that is not a repository root "
        f"(R2-CR-01): {resolved}"
    )


def _git_argument_refusal(repo: Path, git_args: tuple[str, ...], env: dict[str, str]) -> None:
    """R3-CR-01 (28-REVIEW-3.md): refuse, before any git process starts, every argument or
    environment shape that sends a throwaway git command somewhere other than `repo`.

    `_protected_root_refusal` inspects the target only, but git applies later arguments on top of
    `_throwaway_git`'s own `-C`. Refused:
    - a redirecting variable (`_REDIRECTING_GIT_ENV_NAMES`) in the child's environment;
    - any argument starting with a `_REFUSED_GIT_OPTION_PREFIXES` entry (`-C`, `--git-dir`,
      `--work-tree`, `--exec-path`, `--config-env`, `--separate-git-dir`, `--template`,
      `--output`, `-o`), in either the separate or the `=` form;
    - `-c` with no setting, or setting `core.worktree`, `core.hooksPath`, `include.*` or
      `includeIf.*` (keys compared case-insensitively, as git does);
    - `init` or `clone` with any positional argument, which names a directory;
    - any argument (or `--option=` value) that is absolute, drive-qualified or has a `..`
      segment, and resolves, against `repo` as git would resolve it, to a path inside or
      containing the EMS root, or inside or containing this repository's root other than under
      its pytest basetemp.
    Pure: reads the file system, never writes it."""
    resolved = Path(repo).resolve()
    ems_root, repo_root, basetemp = _protected_roots()
    redirecting = sorted(_REDIRECTING_GIT_ENV_NAMES & set(env))
    assert not redirecting, (
        f"refusing git with a redirecting variable in its environment (R3-CR-01): {redirecting}"
    )
    arguments = [str(argument) for argument in git_args]
    for index, argument in enumerate(arguments):
        assert not argument.startswith(_REFUSED_GIT_OPTION_PREFIXES), (
            f"refusing git option {argument!r}: it moves where git runs or writes (R3-CR-01)"
        )
        if argument == "-c":
            setting = arguments[index + 1] if index + 1 < len(arguments) else ""
            key = setting.split("=", 1)[0].lower()
            assert (
                key
                and key not in _REFUSED_GIT_CONFIG_KEYS
                and not key.startswith(_REFUSED_GIT_CONFIG_KEY_PREFIXES)
            ), f"refusing git -c {setting!r}: it moves where git runs or reads (R3-CR-01)"
        value = argument
        if argument.startswith("-") and "=" in argument:
            value = argument.split("=", 1)[1]
        candidate = Path(value)
        if candidate.drive or candidate.root or ".." in value.replace("\\", "/").split("/"):
            target = (resolved / candidate).resolve()
            assert not (
                target.is_relative_to(ems_root)
                or ems_root.is_relative_to(target)
                or repo_root.is_relative_to(target)
                or (target.is_relative_to(repo_root) and not target.is_relative_to(basetemp))
            ), (
                f"refusing git argument {argument!r}: it resolves to {target}, inside or "
                "containing a protected root (R3-CR-01)"
            )
    index = 0
    while index < len(arguments) and arguments[index].startswith("-"):
        index += 2 if arguments[index] == "-c" else 1
    verb = arguments[index] if index < len(arguments) else ""
    if verb in _PATH_TAKING_GIT_VERBS:
        positional = [
            argument for argument in arguments[index + 1 :] if not argument.startswith("-")
        ]
        assert not positional, (
            f"refusing git {verb} with a positional directory argument (R3-CR-01): {positional}"
        )


def _throwaway_git(repo: Path, *args: str, tmp_path: Path, stdin: str = "") -> str:
    """Run one git command against a throwaway repository under `tmp_path`.

    Three assertions run **before** `subprocess.run` is reached, and all are absolute: the target
    must not be this repository's root, it must live under the test's own `tmp_path`, and the
    environment handed to the child must carry no variable that can redirect git away from that
    target. This helper is the only place in Phase 20 where a git write verb is spelled at all, and
    T-1-11 makes a single mistaken invocation against this worktree unrecoverable -- there is no
    `git checkout`, `reset`, `restore`, `clean` or `stash` available to undo it.

    The third assertion exists because the first two provably cannot cover it: `GIT_DIR` outranks
    `-C`, so an ambient `GIT_DIR` redirects the command at the repository it names no matter what
    `resolved` says. Phase 24's deferred item 3 records that happening to this repository's refs.

    A fourth refusal, `_protected_root_refusal`, then refuses the target by where it is, whatever
    `tmp_path` the caller handed in (28-REVIEW-2.md R2-CR-01). A fifth, `_git_argument_refusal`,
    refuses the arguments and environment that would move where git runs or writes away from that
    target (28-REVIEW-3.md R3-CR-01).
    """
    resolved = Path(repo).resolve()
    assert resolved != REPO_ROOT.resolve(), (
        f"refusing to run git {args[:2]!r} against this repository's root (T-1-11): {resolved}"
    )
    assert resolved.is_relative_to(Path(tmp_path).resolve()), (
        f"refusing to run git {args[:2]!r} outside the test's tmp_path: {resolved}"
    )
    env = _allowlisted_git_env()
    redirecting = {"GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_COMMON_DIR"} & set(env)
    assert not redirecting, (
        f"refusing to run git {args[:2]!r} with a redirecting variable in its environment: "
        f"{sorted(redirecting)}"
    )
    _protected_root_refusal(resolved, args)
    _git_argument_refusal(resolved, args, env)
    completed = subprocess.run(
        ["git", "-C", str(resolved), *args],
        capture_output=True,
        check=True,
        input=stdin.encode("utf-8"),
        env=env,
    )
    return completed.stdout.decode("utf-8", errors="replace").strip()


def _build_throwaway_history(tmp_path: Path) -> dict[str, str]:
    """A four-commit throwaway history built with plumbing only, plus a remote-tracking ref.

    Shape: `c0` is the merge base; `o1` and `o2` stand in for the origin-only commits; `l1` is this
    branch's own commit off `c0`. `refs/remotes/origin/main` is pointed at `o2` with a reflog
    message spelled exactly as a real fetch spells it.

    Returns the object names plus the repository path, so every caller addresses commits by full
    SHA, never by ref name.
    """
    repo = Path(tmp_path) / "throwaway"
    repo.mkdir()
    _throwaway_git(repo, "-c", "init.defaultBranch=main", "init", "-q", tmp_path=tmp_path)
    for setting, value in (
        ("user.name", "Throwaway Author"),
        ("user.email", "throwaway@example.invalid"),
        ("core.logAllRefUpdates", "always"),
    ):
        _throwaway_git(repo, "config", setting, value, tmp_path=tmp_path)

    empty_tree = _throwaway_git(repo, "mktree", tmp_path=tmp_path, stdin="")
    c0 = _throwaway_git(repo, "commit-tree", empty_tree, "-m", "base c0", tmp_path=tmp_path)
    o1 = _throwaway_git(
        repo, "commit-tree", empty_tree, "-p", c0, "-m", "origin one", tmp_path=tmp_path
    )
    o2 = _throwaway_git(
        repo, "commit-tree", empty_tree, "-p", o1, "-m", "origin two", tmp_path=tmp_path
    )
    l1 = _throwaway_git(
        repo, "commit-tree", empty_tree, "-p", c0, "-m", "local one", tmp_path=tmp_path
    )

    _throwaway_git(repo, "symbolic-ref", "HEAD", "refs/heads/main", tmp_path=tmp_path)
    _throwaway_git(repo, "update-ref", "-m", "commit: local one", "HEAD", l1, tmp_path=tmp_path)
    _throwaway_git(
        repo,
        "update-ref",
        "-m",
        "fetch origin main: fast-forward",
        "refs/remotes/origin/main",
        o2,
        tmp_path=tmp_path,
    )
    return {
        "repo": str(repo),
        "empty_tree": empty_tree,
        "c0": c0,
        "o1": o1,
        "o2": o2,
        "l1": l1,
    }


def _throwaway_repository_with_one_commit(tmp_path: Path, name: str) -> tuple[Path, str]:
    """A throwaway repository under `tmp_path` holding exactly one commit and no ref but `HEAD`.

    Smaller than `_build_throwaway_history` on purpose: the tab-separator tests need a real commit
    to point a real ref at, and nothing else. `core.logAllRefUpdates=always` so the ref update
    under test actually produces a reflog file to read back.
    """
    repo = Path(tmp_path) / name
    repo.mkdir()
    _throwaway_git(repo, "-c", "init.defaultBranch=main", "init", "-q", tmp_path=tmp_path)
    for setting, value in (
        ("user.name", "Throwaway Author"),
        ("user.email", "throwaway@example.invalid"),
        ("core.logAllRefUpdates", "always"),
    ):
        _throwaway_git(repo, "config", setting, value, tmp_path=tmp_path)
    empty_tree = _throwaway_git(repo, "mktree", tmp_path=tmp_path, stdin="")
    commit = _throwaway_git(repo, "commit-tree", empty_tree, "-m", "base", tmp_path=tmp_path)
    return repo, commit


def _reflog_lines_written_for(repo: Path, ref: str) -> list[str]:
    """The lines git itself wrote to `<repo>/.git/logs/<ref>`, read as raw bytes.

    Read from the file rather than through any git verb, and never assembled in this file: a
    hand-typed fixture is exactly what would let these tests drift away from what git writes.
    """
    path = Path(repo) / ".git" / "logs" / Path(ref)
    text = path.read_bytes().decode("utf-8", errors="replace")
    return [line for line in text.split("\n") if line]


def _reflog_line(
    old: str,
    new: str,
    message: str,
    *,
    epoch: str = "1787850572",
    timezone: str = "-0400",
) -> str:
    return f"{old} {new} {_SYNTHETIC_IDENTITY} {epoch} {timezone}\t{message}"


def _write_reflog(path: Path, lines: list[str]) -> Path:
    """Write a synthetic reflog with LF terminators, as git itself writes one."""
    path.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))
    return path


def _only_merge_base_is_in_bounds(commit: str) -> bool:
    """A pure stand-in for the ancestry predicate, so the synthetic moderate-layer controls need no
    git call and cannot depend on this repository's history at all."""
    return commit == MERGE_BASE_COMMIT


# ---------------------------------------------------------------------------------------------
# Module-scope fixtures: the live proof is built once, because the origin-only walk is the most
# expensive read in this file.
# ---------------------------------------------------------------------------------------------


@pytest.fixture(scope="module")
def live_proof() -> dict:
    return p.build_read_only_proof(
        repository_root=REPO_ROOT,
        origin_commit=ORIGIN_MAIN_COMMIT,
        merge_base_commit=MERGE_BASE_COMMIT,
    )


@pytest.fixture(scope="module")
def live_layers(live_proof) -> dict:
    return {layer["layer"]: layer for layer in live_proof["layers"]}


@pytest.fixture(scope="module")
def origin_only() -> tuple[str, ...]:
    return p.origin_only_commits(
        repository_root=REPO_ROOT,
        origin_commit=ORIGIN_MAIN_COMMIT,
        merge_base_commit=MERGE_BASE_COMMIT,
    )


# ---------------------------------------------------------------------------------------------
# The strong layer, live (T-20-24)
# ---------------------------------------------------------------------------------------------


def test_the_merge_base_with_origin_main_is_still_the_pinned_commit(live_layers) -> None:
    strong = live_layers["STRONG"]
    assert strong["facts"]["merge_base_of_head_and_origin"] == MERGE_BASE_COMMIT
    assert strong["holds"] is True
    assert strong["reason"] is None


def test_no_origin_main_only_commit_is_reachable_from_head(live_layers, live_proof) -> None:
    strong = live_layers["STRONG"]
    assert strong["facts"]["origin_only_commits_reachable_from_head"] == 0
    assert live_proof["origin_only_commit_count"] == p.ORIGIN_ONLY_COMMIT_COUNT
    assert live_proof["origin_only_commit_count"] == PINNED_ORIGIN_ONLY_COUNT


def test_the_origin_only_walk_agrees_with_git_rev_list(origin_only) -> None:
    """The walk is built from `cat-file commit` parent headers through the four-verb reader; git's
    own `rev-list` is a different implementation reached from test code. Agreement between them is
    what makes the 83 a measurement rather than a restatement."""
    listed = _git_text(
        ["rev-list", f"{MERGE_BASE_COMMIT}..{ORIGIN_MAIN_COMMIT}"]
    ).splitlines()
    assert len(listed) == PINNED_ORIGIN_ONLY_COUNT
    assert set(origin_only) == {line.strip() for line in listed}
    assert len(origin_only) == len(set(origin_only))


# ---------------------------------------------------------------------------------------------
# The ref layer, live (T-20-25, D20-13)
# ---------------------------------------------------------------------------------------------


def test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch(
    live_layers,
) -> None:
    """If this goes red, someone fetched. The response is a dated supersession record naming what
    moved and why it was authorised -- never an edit to `PINNED_ORIGIN_MAIN_NEWEST_REFLOG`."""
    ref = live_layers["REF"]
    assert ref["facts"]["ref_value"] == ORIGIN_MAIN_COMMIT
    newest = ref["facts"]["newest_reflog_entry"]
    assert newest is not None
    for key, value in p.PINNED_ORIGIN_MAIN_NEWEST_REFLOG.items():
        assert newest[key] == value, (key, newest[key], value)
    assert "email" not in newest and "name" not in newest
    assert ref["holds"] is True
    assert ref["reason"] is None


# ---------------------------------------------------------------------------------------------
# The moderate layer, live (T-20-26)
# ---------------------------------------------------------------------------------------------


def test_no_head_reflog_entry_names_origin_main_or_an_origin_only_commit(live_layers) -> None:
    moderate = live_layers["MODERATE"]
    assert moderate["facts"]["sha_field_hits"] == 0
    assert moderate["facts"]["message_abbreviation_hits"] == 0
    assert moderate["facts"]["subject_hits"] == 0
    assert moderate["reason"] is None


def test_every_head_reflog_movement_naming_origin_main_ends_at_or_before_the_merge_base(
    live_layers,
) -> None:
    moderate = live_layers["MODERATE"]
    assert moderate["facts"]["origin_main_movements_beyond_merge_base"] == 0
    assert moderate["holds"] is True
    # The count of conforming movements is deliberately absent: reflog expiry would move it, and a
    # number that drops on garbage collection is not a finding.
    assert "origin_main_movements_within_merge_base" not in moderate["facts"]


def test_the_layers_hold_together_and_cover_what_they_claim(live_proof, live_layers) -> None:
    assert live_proof["all_layers_hold"] is True
    assert [layer["layer"] for layer in live_proof["layers"]] == list(p.LAYERS)
    for name, layer in live_layers.items():
        assert tuple(layer["covers"]) == p.LAYER_COVERAGE[name]
        assert tuple(layer["enforcing_tests"]) == p.LAYER_ENFORCING_TESTS[name]
    assert tuple(live_proof["unprovable"]) == p.UNPROVABLE_BY_THESE_LAYERS


# ---------------------------------------------------------------------------------------------
# Reflog parsing
# ---------------------------------------------------------------------------------------------


def test_a_real_reflog_line_parses_without_any_identity_field() -> None:
    line = _reflog_line(_LOCAL_A, _LOCAL_B, "fetch origin main: fast-forward")
    parsed = p.parse_reflog_line(line)
    assert parsed == {
        "old": _LOCAL_A,
        "new": _LOCAL_B,
        "timestamp": "1787850572 -0400",
        "message": "fetch origin main: fast-forward",
    }
    assert "synthetic@example.invalid" not in repr(parsed)
    assert p.message_kind(parsed["message"]) == "fetch"
    assert p.message_subject(parsed["message"]) == "fast-forward"


def test_the_newest_reflog_entry_is_the_last_line_not_the_latest_timestamp(tmp_path) -> None:
    """git appends; it does not sort. A clock that stepped backwards between two operations must
    not let the earlier operation present itself as the newest one."""
    path = _write_reflog(
        tmp_path / "HEAD",
        [
            _reflog_line(_ZERO_SHA, _LOCAL_A, "commit (initial): first", epoch="2000000000"),
            _reflog_line(_LOCAL_A, _LOCAL_B, "commit: second", epoch="1000000000"),
        ],
    )
    entries = p.read_reflog(path)
    assert len(entries) == 2
    assert entries[-1]["timestamp"] == "1000000000 -0400"
    assert entries[-1]["message"] == "commit: second"


def test_a_message_less_ref_update_writes_a_tab_less_line(tmp_path) -> None:
    """Phase 24 deferred item 4: git omits the tab separator entirely when a ref update carries no
    reason, so a tab-less line is git's own output and a valid entry with an empty message.

    Built from a real `update-ref` with no `-m` and read back from the reflog file git wrote, never
    from a typed string. The defect this closes survived precisely because the parser's fixtures
    were all hand-assembled and every one of them carried a tab.
    """
    repo, commit = _throwaway_repository_with_one_commit(tmp_path, "message-less")
    _throwaway_git(repo, "update-ref", "refs/heads/quiet", commit, tmp_path=tmp_path)

    lines = _reflog_lines_written_for(repo, "refs/heads/quiet")
    assert len(lines) == 1, lines
    assert "\t" not in lines[0], f"git wrote a tab where this test measured none: {lines[0]!r}"

    parsed = p.parse_reflog_line(lines[0])
    assert parsed["old"] == _ZERO_SHA
    assert parsed["new"] == commit
    assert parsed["message"] == ""
    # The identity guarantee is unchanged by accepting this shape.
    assert set(parsed) == {"old", "new", "timestamp", "message"}
    assert "throwaway@example.invalid" not in repr(parsed)
    # And the whole-file reader accepts it too, which is what every caller actually uses.
    reflog_path = Path(repo) / ".git" / "logs" / "refs" / "heads" / "quiet"
    assert [entry["message"] for entry in p.read_reflog(reflog_path)] == [""]


def test_a_ref_update_with_a_reason_writes_the_tab(tmp_path) -> None:
    """The companion measurement, from the same throwaway shape: with `-m`, git writes the tab and
    the message round-trips. Without both halves, "git omits the tab" is an assertion about one
    observation rather than a contrast."""
    repo, commit = _throwaway_repository_with_one_commit(tmp_path, "with-a-reason")
    reason = "fetch origin main: fast-forward"
    _throwaway_git(repo, "update-ref", "-m", reason, "refs/heads/loud", commit, tmp_path=tmp_path)

    lines = _reflog_lines_written_for(repo, "refs/heads/loud")
    assert len(lines) == 1, lines
    assert lines[0].count("\t") == 1, (
        f"git wrote no tab for a ref update carrying a reason: {lines[0]!r}"
    )

    parsed = p.parse_reflog_line(lines[0])
    assert parsed["old"] == _ZERO_SHA
    assert parsed["new"] == commit
    assert parsed["message"] == reason
    assert set(parsed) == {"old", "new", "timestamp", "message"}


def test_the_throwaway_helper_rebuilds_its_environment(tmp_path, monkeypatch) -> None:
    """The hazard the two tests above would otherwise recreate, since `update-ref` is the verb in
    Phase 24 deferred item 3's own story: `GIT_DIR` outranks `-C`, so an ambient one redirects a
    write at whatever repository it names and no path-shaped assertion can see it.

    The planted `GIT_DIR` points inside `tmp_path`. If the rebuild ever regressed to a filter that
    let it through, the redirected write would land on that decoy and this test would report it --
    never on this repository, which is why planting it here is safe to do at all.
    """
    decoy = Path(tmp_path) / "decoy.git"
    monkeypatch.setenv("GIT_DIR", str(decoy))
    monkeypatch.setenv("GIT_WORK_TREE", str(Path(tmp_path) / "decoy-work"))
    monkeypatch.setenv("GIT_INDEX_FILE", str(Path(tmp_path) / "decoy-index"))

    env = _allowlisted_git_env()
    assert "GIT_DIR" not in env
    assert "GIT_WORK_TREE" not in env
    assert "GIT_INDEX_FILE" not in env

    repo, commit = _throwaway_repository_with_one_commit(tmp_path, "env-rebuilt")
    _throwaway_git(repo, "update-ref", "refs/heads/planted", commit, tmp_path=tmp_path)

    assert _throwaway_git(repo, "rev-parse", "refs/heads/planted", tmp_path=tmp_path) == commit
    assert not decoy.exists(), f"a planted GIT_DIR redirected the write to {decoy}"


def test_the_repository_read_helper_ignores_a_planted_git_dir(tmp_path, monkeypatch) -> None:
    """`_git_text` is the independent measurement every cross-check here leans on, and `GIT_DIR`
    outranks its `-C` exactly as it outranks `_throwaway_git`'s. An ambient one would make those
    cross-checks read the repository it names instead of this one -- silently, and read-only, so
    nothing would fail.

    The planted `GIT_DIR` names a real throwaway repository under `tmp_path`, so a regression reads
    that repository's git directory rather than erroring. The verb is `rev-parse`, a read, so the
    plant cannot write to either repository.
    """
    expected = Path(_git_text(["rev-parse", "--absolute-git-dir"])).resolve()
    repo, _commit = _throwaway_repository_with_one_commit(tmp_path, "git-dir-decoy")
    decoy = (repo / ".git").resolve()
    monkeypatch.setenv("GIT_DIR", str(decoy))

    observed = Path(_git_text(["rev-parse", "--absolute-git-dir"])).resolve()

    assert observed != decoy, f"a planted GIT_DIR redirected _git_text to {decoy}"
    assert observed == expected


def test_a_malformed_reflog_line_is_refused() -> None:
    """The three refusals that survive item 4's narrowing, driven one at a time.

    Accepting the tab-less shape narrowed one refusal; it removed none and added no refusal code.
    The run-on line below is the case the withdrawn "no tab separator" refusal used to catch: it is
    still refused, now by the timestamp check, because its last two space-separated fields are
    words rather than an epoch and a timezone.
    """
    short_header = f"{_LOCAL_A} {_LOCAL_B} 1787850572 -0400"
    with pytest.raises(p.ReadOnlyProofRefusedError, match="header fields"):
        p.parse_reflog_line(short_header)

    short_sha = _reflog_line(_LOCAL_A[:39], _LOCAL_B, "commit: short old field")
    with pytest.raises(p.ReadOnlyProofRefusedError, match="is not a 40-hex object name"):
        p.parse_reflog_line(short_sha)

    not_hex = _reflog_line(_LOCAL_A, "z" * 40, "commit: non-hex new field")
    with pytest.raises(p.ReadOnlyProofRefusedError, match="is not a 40-hex object name"):
        p.parse_reflog_line(not_hex)

    bad_epoch = _reflog_line(_LOCAL_A, _LOCAL_B, "commit: unparsed epoch", epoch="yesterday")
    with pytest.raises(p.ReadOnlyProofRefusedError, match="is not a timestamp"):
        p.parse_reflog_line(bad_epoch)

    bad_zone = _reflog_line(_LOCAL_A, _LOCAL_B, "commit: unparsed zone", timezone="-04:00")
    with pytest.raises(p.ReadOnlyProofRefusedError, match="is not a timestamp"):
        p.parse_reflog_line(bad_zone)

    run_on = f"{_LOCAL_A} {_LOCAL_B} {_SYNTHETIC_IDENTITY} 1787850572 -0400 no tab here"
    with pytest.raises(p.ReadOnlyProofRefusedError, match="is not a timestamp"):
        p.parse_reflog_line(run_on)


# ---------------------------------------------------------------------------------------------
# The moderate layer's RED controls, on synthetic reflogs under tmp_path
# ---------------------------------------------------------------------------------------------


def _moderate(path: Path, *, origin_only: tuple[str, ...], subjects: frozenset[str]) -> dict:
    return p.moderate_layer(
        head_reflog_path=path,
        origin_commit=ORIGIN_MAIN_COMMIT,
        origin_only=origin_only,
        origin_only_subjects=subjects,
        ends_at_or_before_merge_base=_only_merge_base_is_in_bounds,
    )


def test_the_moderate_layer_goes_red_on_a_checkout_of_an_origin_only_commit(
    tmp_path, origin_only
) -> None:
    """The message deliberately carries no abbreviation, so the single hit is unambiguously the
    `new` object-name field rather than the text."""
    planted = origin_only[0]
    path = _write_reflog(
        tmp_path / "HEAD",
        [
            _reflog_line(_ZERO_SHA, _LOCAL_A, "commit (initial): local work"),
            _reflog_line(_LOCAL_A, planted, "checkout: moving from main to a detached head"),
        ],
    )
    layer = _moderate(path, origin_only=origin_only, subjects=frozenset())
    assert layer["holds"] is False
    assert layer["reason"] is None
    assert layer["facts"]["sha_field_hits"] == 1
    assert layer["facts"]["message_abbreviation_hits"] == 0
    assert layer["facts"]["subject_hits"] == 0
    assert layer["facts"]["origin_main_movements_beyond_merge_base"] == 0


def test_the_moderate_layer_goes_red_on_a_cherry_pick_with_an_unedited_subject(
    tmp_path, origin_only
) -> None:
    """`20-RESEARCH.md` Pitfall 3, corrected: a cherry-pick's reflog message carries the SOURCE
    commit's subject, not its object id. The new commit's own id is unrelated to the source's, so
    the subject line is the only field in the entry that names what was picked."""
    planted = origin_only[0]
    subject = _git_text(["log", "-1", "--format=%s", planted])
    assert subject, "the planted origin-only commit has no subject line to cherry-pick"
    path = _write_reflog(
        tmp_path / "HEAD",
        [
            _reflog_line(_ZERO_SHA, _LOCAL_A, "commit (initial): local work"),
            _reflog_line(_LOCAL_A, _LOCAL_B, f"cherry-pick: {subject}"),
        ],
    )
    layer = _moderate(path, origin_only=origin_only, subjects=frozenset({subject}))
    assert layer["holds"] is False
    assert layer["facts"]["subject_hits"] == 1
    assert layer["facts"]["sha_field_hits"] == 0


def test_the_moderate_layer_goes_red_on_a_pull_of_origin_main_beyond_the_merge_base(
    tmp_path,
) -> None:
    path = _write_reflog(
        tmp_path / "HEAD",
        [
            _reflog_line(_ZERO_SHA, _LOCAL_A, "commit (initial): local work"),
            _reflog_line(
                _LOCAL_A,
                _BEYOND_THE_MERGE_BASE,
                "pull origin main: Merge made by the 'ort' strategy.",
            ),
        ],
    )
    layer = _moderate(path, origin_only=(), subjects=frozenset())
    assert layer["holds"] is False
    assert layer["facts"]["origin_main_movements_beyond_merge_base"] == 1
    assert layer["facts"]["sha_field_hits"] == 0


def test_a_pull_ending_exactly_at_the_merge_base_holds(tmp_path) -> None:
    """The RECON-02 adjacency edge: ancestor-OR-EQUAL. A pull that ends exactly at the merge base
    incorporated nothing origin-only, and an off-by-one that made equality a violation would turn
    this repository's own three historical pulls red."""
    path = _write_reflog(
        tmp_path / "HEAD",
        [
            _reflog_line(_ZERO_SHA, _LOCAL_A, "commit (initial): local work"),
            _reflog_line(
                _LOCAL_A,
                MERGE_BASE_COMMIT,
                "pull --ff-only origin main: Fast-forward",
            ),
        ],
    )
    layer = _moderate(path, origin_only=(), subjects=frozenset())
    assert layer["holds"] is True
    assert layer["facts"]["origin_main_movements_beyond_merge_base"] == 0


def test_the_moderate_layer_goes_red_when_the_head_reflog_is_missing(tmp_path) -> None:
    """Absence is never a vacuous pass. A deleted HEAD reflog is exactly what an
    operation-then-cleanup would leave behind."""
    layer = _moderate(
        tmp_path / "absent-HEAD", origin_only=(), subjects=frozenset()
    )
    assert layer["holds"] is False
    assert layer["reason"] == p.REFLOG_UNAVAILABLE
    assert set(layer["facts"].values()) == {0}


# ---------------------------------------------------------------------------------------------
# Throwaway-repository RED controls (T-20-24, T-20-25, T-20-28)
# ---------------------------------------------------------------------------------------------


def test_the_strong_layer_holds_on_a_throwaway_baseline_and_goes_red_on_an_origin_merge(
    tmp_path,
) -> None:
    """The plan spells this name `..._holds_on_the_throwaway_baseline_and_goes_red_when_an_origin_
    only_commit_is_merged`; that form puts its own `def` line at 108 columns, and this repository
    pins the line-length gate's exemption classes by exact identity. The name is shortened, the
    two legs it names are both here, and `LAYER_ENFORCING_TESTS` cites the shortened form."""
    built = _build_throwaway_history(tmp_path)
    repo = Path(built["repo"])
    walked = p.origin_only_commits(
        repository_root=repo, origin_commit=built["o2"], merge_base_commit=built["c0"]
    )
    assert set(walked) == {built["o1"], built["o2"]}

    baseline = p.strong_layer(
        repository_root=repo,
        head_commit=built["l1"],
        origin_commit=built["o2"],
        merge_base_commit=built["c0"],
        origin_only=walked,
    )
    assert baseline["holds"] is True
    assert baseline["facts"]["merge_base_of_head_and_origin"] == built["c0"]
    assert baseline["facts"]["origin_only_commits_reachable_from_head"] == 0

    merged = _throwaway_git(
        repo,
        "commit-tree",
        built["empty_tree"],
        "-p",
        built["l1"],
        "-p",
        built["o2"],
        "-m",
        "merge origin two into local one",
        tmp_path=tmp_path,
    )
    _throwaway_git(
        repo, "update-ref", "-m", "merge origin two", "HEAD", merged, tmp_path=tmp_path
    )

    after = p.strong_layer(
        repository_root=repo,
        head_commit=merged,
        origin_commit=built["o2"],
        merge_base_commit=built["c0"],
        origin_only=walked,
    )
    assert after["holds"] is False
    assert after["facts"]["origin_only_commits_reachable_from_head"] == 2
    assert after["facts"]["merge_base_of_head_and_origin"] == built["o2"]


def _throwaway_ref_reflog(repo: Path) -> Path:
    return repo / ".git" / "logs" / "refs" / "remotes" / "origin" / "main"


def test_the_ref_layer_goes_red_when_the_ref_moves(tmp_path) -> None:
    built = _build_throwaway_history(tmp_path)
    repo = Path(built["repo"])
    reflog_path = _throwaway_ref_reflog(repo)
    pinned = dict(p.read_reflog(reflog_path)[-1])
    assert pinned["new"] == built["o2"]
    assert pinned["message"] == "fetch origin main: fast-forward"

    holding = p.ref_layer(
        repository_root=repo,
        reflog_path=reflog_path,
        origin_ref=p.ORIGIN_MAIN_REF,
        origin_commit=built["o2"],
        pinned_newest=pinned,
    )
    assert holding["holds"] is True

    _throwaway_git(
        repo,
        "update-ref",
        "-m",
        "fetch origin main: forced update",
        "refs/remotes/origin/main",
        built["o1"],
        tmp_path=tmp_path,
    )
    moved = p.ref_layer(
        repository_root=repo,
        reflog_path=reflog_path,
        origin_ref=p.ORIGIN_MAIN_REF,
        origin_commit=built["o2"],
        pinned_newest=pinned,
    )
    assert moved["holds"] is False
    assert moved["facts"]["ref_value"] == built["o1"]
    assert moved["facts"]["newest_reflog_entry"]["new"] == built["o1"]


def test_the_ref_layer_goes_red_when_its_reflog_is_missing(tmp_path) -> None:
    built = _build_throwaway_history(tmp_path)
    repo = Path(built["repo"])
    reflog_path = _throwaway_ref_reflog(repo)
    pinned = dict(p.read_reflog(reflog_path)[-1])
    # Removing a file this test itself created, inside tmp_path -- never a git verb, and never a
    # path inside this repository (T-1-11).
    reflog_path.unlink()

    layer = p.ref_layer(
        repository_root=repo,
        reflog_path=reflog_path,
        origin_ref=p.ORIGIN_MAIN_REF,
        origin_commit=built["o2"],
        pinned_newest=pinned,
    )
    assert layer["holds"] is False
    assert layer["reason"] == p.REFLOG_UNAVAILABLE
    assert layer["facts"]["newest_reflog_entry"] is None
    # The ref itself is still readable: absence of the reflog, not absence of the ref, is what
    # turned this red.
    assert layer["facts"]["ref_value"] == built["o2"]


def test_the_throwaway_git_helper_refuses_this_repository_root(tmp_path, monkeypatch) -> None:
    """T-20-28: the refusal must fire before `subprocess.run` is reached, not after it returns."""

    def _fail_if_called(*args, **kwargs):
        pytest.fail("subprocess.run must not be invoked for this repository's root")

    monkeypatch.setattr(subprocess, "run", _fail_if_called)
    with pytest.raises(AssertionError, match="refusing to run git"):
        _throwaway_git(REPO_ROOT, "update-ref", "HEAD", _LOCAL_A, tmp_path=tmp_path)

    outside = Path(tmp_path).parent
    with pytest.raises(AssertionError, match="outside the test's tmp_path"):
        _throwaway_git(outside, "update-ref", "HEAD", _LOCAL_A, tmp_path=tmp_path)


# ---------------------------------------------------------------------------------------------
# Capability isolation (T-20-29)
# ---------------------------------------------------------------------------------------------


def test_the_proof_module_reaches_subprocess_only_through_the_git_reader(monkeypatch) -> None:
    assert_reach_only_sanctioned_subprocess_readers(
        PROOF_SOURCE,
        "hayes_verify.demo1a_readonly_proof",
        monkeypatch,
        sanctioned=SANCTIONED_SUBPROCESS_READERS,
    )


def test_the_proof_reach_check_fires_on_a_network_violator(monkeypatch) -> None:
    """The non-vacuity leg: the proof above must be capable of failing."""
    fixture = purity.FIXTURES / "violator_toplevel_network.py"
    with pytest.raises(AssertionError, match="network imports present"):
        assert_reach_only_sanctioned_subprocess_readers(
            fixture,
            "fixtures.violator_toplevel_network",
            monkeypatch,
            sanctioned=SANCTIONED_SUBPROCESS_READERS,
        )


# ---------------------------------------------------------------------------------------------
# Task 2: the proof, and its written limits, inside the committed record (T-20-27, T-20-30)
# ---------------------------------------------------------------------------------------------

# One distinctive phrase per unprovable code. The statement is authored prose, so the check is
# that it actually NAMES each case a reader would need to know about -- not that it repeats the
# code, which prose would not do and which would be satisfied by pasting the enum in.
_UNPROVABLE_KEYWORDS: Final[dict[str, str]] = {
    "FETCH_THAT_MOVED_NO_REF": "fetch that moved no ref",
    "OPERATION_PERFORMED_AND_REVERTED_IN_ANOTHER_CLONE": "another clone",
    "REFLOG_EXPIRY_OR_DELETION": "reflog expiry",
    "PUSH_IS_A_REMOTE_SIDE_FACT": "a push is a fact about the remote",
    "CHERRY_PICK_WITH_AN_EDITED_SUBJECT_OR_NO_COMMIT": "cherry-pick with an edited subject",
}


@pytest.fixture(scope="module")
def committed_record() -> dict | None:
    """`None` rather than an error when the record has not been written yet, so a test that needs
    it fails on its own assertion instead of collapsing into a fixture error (20-01's precedent)."""
    if not recon.RECORD_PATH.is_file():
        return None
    return json.loads(recon.RECORD_PATH.read_text(encoding="utf-8"))


def _schema() -> dict:
    return json.loads(recon.SCHEMA_PATH.read_text(encoding="utf-8"))


def _schema_errors(record: dict) -> list[str]:
    return [
        f"{error.json_path}: {error.message}"
        for error in Draft202012Validator(_schema()).iter_errors(record)
    ]


def _proof(committed_record: dict | None) -> dict:
    assert committed_record is not None, (
        "the reconciliation record has not been written yet, so it carries no read_only_proof"
    )
    return committed_record["read_only_proof"]


def test_the_committed_record_carries_a_holding_read_only_proof(committed_record) -> None:
    proof = _proof(committed_record)
    assert [layer["layer"] for layer in proof["layers"]] == list(p.LAYERS)
    assert all(layer["holds"] for layer in proof["layers"])
    assert all(layer["reason"] is None for layer in proof["layers"])
    assert proof["all_layers_hold"] is True
    assert proof["origin_only_commit_count"] == PINNED_ORIGIN_ONLY_COUNT


def test_the_strong_layer_never_claims_cherry_pick_coverage(committed_record) -> None:
    """`20-RESEARCH.md` Pitfall 3, corrected. A cherry-picked change arrives as a NEW commit with
    a new object id, so reachability cannot see it. A strong layer that claimed cherry-pick
    coverage would be the record claiming more than it proves -- the exact failure this phase's
    disclosure exists to prevent."""
    by_name = {layer["layer"]: layer for layer in _proof(committed_record)["layers"]}
    assert [code for code in by_name["STRONG"]["covers"] if "CHERRY" in code] == []
    assert "CHERRY_PICK_WITH_AN_UNEDITED_SUBJECT" in by_name["MODERATE"]["covers"]
    for name, layer in by_name.items():
        assert tuple(layer["covers"]) == p.LAYER_COVERAGE[name]


def test_every_layer_names_only_defined_enforcing_tests(committed_record) -> None:
    """A citation to a test that does not exist reads exactly like a citation to one that does."""
    defined = {
        node.name
        for node in ast.parse(Path(__file__).read_text(encoding="utf-8")).body
        if isinstance(node, ast.FunctionDef)
    }
    cited = [
        entry
        for layer in _proof(committed_record)["layers"]
        for entry in layer["enforcing_tests"]
    ]
    assert cited, "no layer cites an enforcing test, so this check would pass vacuously"
    for entry in cited:
        file_part, separator, name = entry.partition("::")
        assert separator, entry
        assert file_part == "tests/test_demo1a_readonly_proof.py", entry
        assert name in defined, f"{entry} names no test function defined in this file"
    # Non-vacuity: the membership check must be capable of failing.
    assert "test_a_name_no_function_in_this_file_carries" not in defined


def test_the_record_discloses_every_unprovable_case(committed_record) -> None:
    proof = _proof(committed_record)
    assert proof["unprovable"] == list(p.UNPROVABLE_BY_THESE_LAYERS)
    assert len(proof["unprovable"]) == 5
    assert len(set(proof["unprovable"])) == 5


def test_the_read_only_proof_limits_statement_names_each_unprovable_case(
    committed_record,
) -> None:
    """The structured list and the prose must agree. A record whose `unprovable` array named five
    cases while its statement discussed three would disclose less to a human reader than to a
    machine one, and the human reader is the one the disclosure is for."""
    statement = _proof(committed_record)["statement"]
    assert len(statement) >= recon.NARRATIVE_MINIMUM_LENGTH
    assert set(_UNPROVABLE_KEYWORDS) == set(p.UNPROVABLE_BY_THESE_LAYERS)
    lowered = statement.lower()
    for code, phrase in _UNPROVABLE_KEYWORDS.items():
        assert phrase in lowered, f"the statement does not name {code}"
    # It also states what it is: agent-authored, with no developer review claimed anywhere.
    assert "no developer review" in lowered
    assert recon.ruling_claim_hits({"rows": []}) == []


def test_the_narrative_loader_refuses_missing_unknown_and_empty_blocks(tmp_path) -> None:
    good = json.loads(recon.NARRATIVE_PATH.read_text(encoding="utf-8"))
    # Positive control first: without it, every refusal below could be a loader that refuses all.
    assert recon.load_narrative(recon.NARRATIVE_PATH)["read-only-proof-limits"]

    def _refuses(name: str, payload: object) -> None:
        path = tmp_path / name
        if isinstance(payload, str):
            path.write_text(payload, encoding="utf-8")
        else:
            path.write_text(json.dumps(payload), encoding="utf-8")
        with pytest.raises(recon.ReconciliationRefusedError, match="NARRATIVE_INVALID"):
            recon.load_narrative(path)

    with pytest.raises(recon.ReconciliationRefusedError, match="NARRATIVE_INVALID"):
        recon.load_narrative(tmp_path / "there-is-no-such-file.json")

    _refuses("unparseable.json", "{ this is not json")

    undeclared = copy.deepcopy(good)
    undeclared["blocks"]["an-undeclared-slug"] = "x" * 200
    _refuses("undeclared.json", undeclared)

    missing = copy.deepcopy(good)
    missing["blocks"] = {}
    _refuses("missing.json", missing)

    short = copy.deepcopy(good)
    short["blocks"]["read-only-proof-limits"] = "too short to disclose anything"
    _refuses("short.json", short)


def test_the_schema_rejects_a_malformed_read_only_proof(committed_record) -> None:
    Draft202012Validator.check_schema(_schema())
    assert committed_record is not None
    assert _schema_errors(committed_record) == [], (
        "the positive control must validate, or every rejection below proves nothing"
    )

    without_unprovable = copy.deepcopy(committed_record)
    del without_unprovable["read_only_proof"]["unprovable"]
    assert _schema_errors(without_unprovable)

    unknown_layer = copy.deepcopy(committed_record)
    unknown_layer["read_only_proof"]["layers"][0]["layer"] = "OVERWHELMING"
    assert _schema_errors(unknown_layer)

    extra_key = copy.deepcopy(committed_record)
    extra_key["read_only_proof"]["surprise"] = 1
    assert _schema_errors(extra_key)

    identity_leak = copy.deepcopy(committed_record)
    by_name = {
        layer["layer"]: layer for layer in identity_leak["read_only_proof"]["layers"]
    }
    by_name["REF"]["facts"]["newest_reflog_entry"]["email"] = "someone@example.invalid"
    assert _schema_errors(identity_leak), (
        "additionalProperties: false on the reflog entry is what structurally forbids an "
        "identity field from entering the record"
    )


def test_no_reflog_identity_enters_the_record(committed_record) -> None:
    """T-20-30. The name and email are read from the real reflog line at test time rather than
    hardcoded, so this test cannot quietly stop checking anything if the line ever changes."""
    assert committed_record is not None
    common = Path(resolve_git_dirs(repository_root=REPO_ROOT)["git_common_dir"])
    reflog_path = common / "logs" / p.ORIGIN_MAIN_REF
    last = reflog_path.read_text(encoding="utf-8", errors="replace").strip().split("\n")[-1]
    fields = last.split("\t")[0].split(" ")
    identity = " ".join(fields[2:-2])
    assert identity, "the reflog line carries no identity segment, so this sweep has nothing to do"
    name = identity.split(" <")[0]
    email = identity.split("<")[-1].rstrip(">")
    assert name and "@" in email, identity

    serialized = recon.RECORD_PATH.read_text(encoding="utf-8")
    assert name not in serialized
    assert email not in serialized
    # And the parser itself never produces one, which is the reason the record cannot carry one.
    parsed = p.parse_reflog_line(last)
    assert name not in repr(parsed)
    assert email not in repr(parsed)
    assert set(parsed) == {"old", "new", "timestamp", "message"}
