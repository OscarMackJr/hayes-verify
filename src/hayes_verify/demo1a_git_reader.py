"""A hardened, read-only, four-verb git reader for Phase 20 (D20-14: copy-and-scope).

This is a *new sibling* module, not an edit of
`src/hayes_verify/stream_git_object_provider.py` (whose allowlist is exactly the four verbs
copied here) and not an edit of `src/hayes_verify/demo0_git_reader.py` (whose own six-verb
allowlist is pinned by its own tests). Both of those are closed surfaces for this phase. This
module carries the same three capability controls, copied verbatim in shape, scoped to the four
verbs Phase 20 needs -- and it widens neither of theirs.

**Critical structural difference from the copy source.** `stream_git_object_provider.py`
hardcodes this repository's own root as a module-level default. Every public function here takes
`repository_root: Path` as a required keyword-only parameter instead, and this module declares no
module-level default root of its own, so a test can drive it against a throwaway repository under
`tmp_path` without touching this one (T-1-11).

**KEPT / ADDED / DROPPED verbs, relative to `stream_git_object_provider.py`'s four, one line of
justification each. Every line reads KEPT. Nothing is added:**

    - `cat-file` -- KEPT. Reads commit objects, raw tree objects and blob bytes at a pinned SHA:
      the whole of this phase's object access (`read_commit`, `read_tree`, `read_blob_bytes`).
    - `rev-parse` -- KEPT. HEAD resolution (`resolve_head_commit`), the git-directory pair
      (`resolve_git_dirs`) and the confinement check's `--show-toplevel`.
    - `for-each-ref` -- KEPT. D20-13's ref pin reads `refs/remotes/origin/main`'s value without
      ever naming a ref where an object name belongs (`resolve_ref`).
    - `merge-base` -- KEPT. D20-15's ancestry layer is `merge-base --is-ancestor`, which computes
      and returns an exit code, touching neither the index nor the working tree.
    - Nothing is ADDED, and nothing is DROPPED. D20-14 pins this allowlist `==` those four verbs.

**`ls-tree` is deliberately absent; the tree walk is a raw `cat-file tree` parse.** A recursive
listing would be the obvious fifth verb. It is not admitted: `parse_raw_tree` reads git's own raw
tree format (`<mode> SP <name> NUL <20 raw sha bytes>`) in Python, so `walk_blobs` and
`diff_tree_blobs` are built from `cat-file` alone.

**No shipped module computes a blob id from local bytes (D20-17, developer ruling 2026-09-15).**
`20-RESEARCH.md` § Pitfall 1 proposed a fifth, blob-hashing git verb in a separate helper module to
decide the `UNTRACKED_SAME` / `UNTRACKED_DIFF` split. The developer ruled against it: the split is
decided in memory by CRLF-to-LF normalised comparison against the origin blob bytes this reader
returns. No such helper module exists in shipped code, and no shipped module invokes such a verb.
Test code may shell out to one for a cross-check, exactly as the Phase 19 byte-unchanged tests
already shell out to read-only git.

**The three capability controls, copied verbatim in shape from `stream_git_object_provider.py`:**

    1. `ALLOWED_GIT_ENV_NAMES` -- the child git receives only the environment variables named
       there, rebuilt fresh rather than inherited and filtered. This closes `GIT_DIR` and
       `GIT_WORK_TREE`, which silently override `-C`.
    2. `GIT_CONFIG_OVERRIDES` -- passed as `-c` before the verb, outranking every configuration
       file, so a `core.fsmonitor` or `core.hooksPath` in a repository or user config cannot make
       an allowlisted read-only verb execute a program.
    3. `repository_root_confirmed` -- wired into `demo1a_reconciliation`'s `build_record` and
       `write_record`, which call it before any git read (CR-01, U-01). A root git does not
       report as its own toplevel is refused with `REPOSITORY_ROOT_UNCONFIRMED`; the gate for
       this control, in this file, is named below, and the call-site gates are named in
       `demo1a_reconciliation`'s own docstring.

`ALLOWED_GIT_VERBS` is checked in `_run_git` *before* the argv list is ever constructed -- the same
ordering both copy sources use -- so an unallowlisted verb never reaches `subprocess.run`.

**A verb allowlist alone is not read-only (CR-01).** A read-only verb can still write: `git status`
refreshes stale cached stat data back into `.git/index`. Every invocation this module makes
therefore carries `--no-optional-locks` ahead of the verb and forces `GIT_OPTIONAL_LOCKS=0` in the
child's environment, so no call this reader makes can mutate the repository it reads, whatever the
verb.

**The object-name guard is stricter than the copy source's, on purpose (D20-13).**
`OBJECT_NAME_PATTERN` admits a full 40-hex SHA only, never git's own 4-character abbreviation
minimum, because D20-13 requires every read of `origin/main` to address its commit by full SHA
rather than by a ref name that a fetch could move. A refname is a separate parameter kind with its
own `REFNAME_PATTERN`, confined to the `refs/` namespace, and it never reaches a position where an
object name is expected. No path argument is ever passed to git by this module at all: every path
is resolved in Python from a tree walk, so no pathspec reaches the argv.

`tests/test_demo1a_git_reader.py` names the gate for each control:
`::test_the_allowlist_is_exactly_the_four_declared_verbs`,
`::test_a_forbidden_verb_raises_before_any_subprocess_call`,
`::test_the_git_environment_is_rebuilt_from_the_allowlist_not_filtered_from_ambient`,
`::test_every_invocation_carries_the_config_overrides_and_disables_optional_locks_before_the_verb`,
`::test_a_malformed_object_name_never_reaches_the_argv`,
`::test_a_refname_outside_the_refs_namespace_never_reaches_the_argv`,
`::test_the_raw_tree_parser_reads_modes_names_and_object_ids`,
`::test_the_raw_tree_parser_refuses_a_truncated_buffer`,
`::test_the_tree_walk_agrees_with_git_ls_tree_at_the_origin_commit`,
`::test_is_ancestor_distinguishes_true_false_and_error`,
`::test_the_repository_root_confinement_check_refuses_a_foreign_root`.

No result is memoized across calls anywhere in this module. `walk_blobs` and `diff_tree_blobs`
each carry a cache local to one invocation -- a tree object is immutable under its own object id,
so reading it twice inside one walk is waste, not currency.
"""

from __future__ import annotations

import os
import re
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import Final

# A whitelist, never a denylist -- four read-only verbs, argued individually in the docstring.
# D20-14 and D20-17 pin this set `==`; adding a fifth needs a fresh developer ruling.
ALLOWED_GIT_VERBS: Final[frozenset[str]] = frozenset(
    {"cat-file", "rev-parse", "for-each-ref", "merge-base"}
)

# Copied verbatim from stream_git_object_provider.py. What git needs to run at all, plus
# HOME/USERPROFILE so it can find user configuration -- safe because GIT_CONFIG_OVERRIDES below
# outranks every config file.
ALLOWED_GIT_ENV_NAMES: Final[frozenset[str]] = frozenset(
    {
        "PATH",
        "PATHEXT",
        "SYSTEMROOT",
        "SystemRoot",
        "WINDIR",
        "COMSPEC",
        "TEMP",
        "TMP",
        "TMPDIR",
        "HOME",
        "USERPROFILE",
        "HOMEDRIVE",
        "HOMEPATH",
        "APPDATA",
        "LOCALAPPDATA",
        "PROGRAMDATA",
        "LANG",
        "LC_ALL",
    }
)

# Copied verbatim from stream_git_object_provider.py. Passed as `-c <setting>` before the verb,
# which outranks every configuration file. Each entry closes a way an allowlisted read-only verb
# can be made to execute a program (CR-03).
GIT_CONFIG_OVERRIDES: Final[tuple[str, ...]] = (
    "core.fsmonitor=false",
    "core.hooksPath=hayes-verify-hooks-intentionally-absent",
    "core.pager=cat",
    "core.askPass=",
    "core.sshCommand=false",
    "credential.helper=",
    "protocol.ext.allow=never",
)

# Every declared capability control paired with the test that gates it, so a control declared in
# this docstring and wired nowhere -- CR-01's shape -- fails a test instead of surviving a review
# (CLAUDE.md § Threat models). Each control name must be a real attribute of this module; each
# gate name must be a real top-level `def` in `tests/test_demo1a_git_reader.py`, checked by `ast`
# rather than by substring search:
# `::test_every_declared_capability_control_names_a_gate_that_exists`.
CAPABILITY_CONTROL_GATES: Final[tuple[tuple[str, str], ...]] = (
    (
        "ALLOWED_GIT_ENV_NAMES",
        "test_the_git_environment_is_rebuilt_from_the_allowlist_not_filtered_from_ambient",
    ),
    (
        "GIT_CONFIG_OVERRIDES",
        (
            "test_every_invocation_carries_the_config_overrides_and_disables_optional_locks_before"
            "_the_verb"
        ),
    ),
    (
        "repository_root_confirmed",
        "test_the_repository_root_confinement_check_refuses_a_foreign_root",
    ),
)

GIT_SUBPROCESS_TIMEOUT_SECONDS: Final[int] = 30

# Full 40-hex SHA-1 object names only (D20-13). Deliberately stricter than the copy source's
# 4-to-40 abbreviation window: an abbreviated name is not an immutable address.
OBJECT_NAME_PATTERN: Final[str] = r"^[0-9a-f]{40}$"
_OBJECT_NAME_RE: Final[re.Pattern[str]] = re.compile(OBJECT_NAME_PATTERN)

# A refname is confined to the `refs/` namespace: `HEAD`, `origin/main` and every other shorthand
# is refused here, so a shorthand can never be resolved in place of a pinned SHA.
REFNAME_PATTERN: Final[str] = r"^refs/[A-Za-z0-9._/-]+$"
_REFNAME_RE: Final[re.Pattern[str]] = re.compile(REFNAME_PATTERN)

# git's raw tree format spells a subtree's mode without a leading zero.
TREE_MODE: Final[str] = "40000"


class UnsupportedGitVerbError(RuntimeError):
    """Raised -- never swallowed -- when a verb outside `ALLOWED_GIT_VERBS` is requested.

    Raising here is deliberate: this is a programming error at the capability boundary. Mirrors
    `stream_git_object_provider.py`'s identically-named exception exactly.
    """


class MalformedObjectNameError(ValueError):
    """Raised -- never swallowed -- when a candidate object name or refname does not match its
    pattern.

    The raise keeps a leading-dash string, an abbreviated SHA, a `HEAD`/`origin/main` shorthand or
    a `commit:path` string out of `subprocess.run`'s argv entirely.
    """


class GitReadError(RuntimeError):
    """Raised when an allowlisted read fails and the caller needs bytes it cannot get.

    Carries the verb, the child's return code and its stderr, so a caller can report what failed
    without re-running anything. Also raised by the pure `parse_raw_tree` on a malformed buffer,
    where `verb`, `returncode` and `stderr` are `None`.
    """

    def __init__(
        self,
        message: str,
        *,
        verb: str | None = None,
        returncode: int | None = None,
        stderr: str | None = None,
    ) -> None:
        super().__init__(message)
        self.verb = verb
        self.returncode = returncode
        self.stderr = stderr


@dataclass(frozen=True)
class TreeEntry:
    """One entry of a raw git tree object: its mode, its name, and its object id."""

    mode: str
    name: str
    object_id: str


def _require_object_name(candidate: str) -> str:
    """Refuse a caller-supplied object name before it reaches `_run_git`'s argv."""
    if not isinstance(candidate, str) or not _OBJECT_NAME_RE.fullmatch(candidate):
        raise MalformedObjectNameError(
            f"object name {candidate!r} does not match {OBJECT_NAME_PATTERN!r}"
        )
    return candidate


def _require_refname(candidate: str) -> str:
    """Refuse a caller-supplied refname before it reaches `_run_git`'s argv."""
    if not isinstance(candidate, str) or not _REFNAME_RE.fullmatch(candidate):
        raise MalformedObjectNameError(
            f"refname {candidate!r} does not match {REFNAME_PATTERN!r}"
        )
    return candidate


def _git_env() -> dict[str, str]:
    """The child git's entire environment, rebuilt from `ALLOWED_GIT_ENV_NAMES` rather than
    inherited and filtered. Four values are then forced over whatever the allowlist carried:
    `GIT_CONFIG_NOSYSTEM=1` (no `--system` config), `GIT_TERMINAL_PROMPT=0` (never block on a
    prompt), `GIT_OPTIONAL_LOCKS=0` (CR-01: no optional index write), and `LC_ALL=C` so parsing
    never depends on an ambient locale."""
    env = {name: value for name, value in os.environ.items() if name in ALLOWED_GIT_ENV_NAMES}
    env["GIT_CONFIG_NOSYSTEM"] = "1"
    env["GIT_TERMINAL_PROMPT"] = "0"
    env["GIT_OPTIONAL_LOCKS"] = "0"
    env["LC_ALL"] = "C"
    return env


def _run_git(verb: str, *args: str, repository_root: Path) -> tuple[int, bytes, str]:
    """Run one allowlisted read-only git verb. The allowlist check is strictly before the argv is
    constructed, so a refused verb never reaches `subprocess.run`."""
    if verb not in ALLOWED_GIT_VERBS:
        raise UnsupportedGitVerbError(
            f"git verb {verb!r} is not on the read-only allowlist {sorted(ALLOWED_GIT_VERBS)!r}"
        )
    config_args: list[str] = []
    for override in GIT_CONFIG_OVERRIDES:
        config_args += ["-c", override]
    completed = subprocess.run(
        # `--no-optional-locks` and every `-c` must precede the verb (CR-01, CR-03).
        [
            "git",
            "--no-optional-locks",
            "-C",
            str(repository_root),
            *config_args,
            verb,
            *args,
        ],
        capture_output=True,
        check=False,
        env=_git_env(),
        timeout=GIT_SUBPROCESS_TIMEOUT_SECONDS,
    )
    stderr = completed.stderr.decode("utf-8", errors="replace")
    return completed.returncode, completed.stdout, stderr


def repository_root_confirmed(*, repository_root: Path) -> bool:
    """Defence in depth behind `ALLOWED_GIT_ENV_NAMES`: ask the child git where it actually is and
    require that it names the root this call was made with. Returns a bool rather than raising --
    a redirected repository is a condition the caller must carry, not a programming error."""
    returncode, out, _stderr = _run_git(
        "rev-parse", "--show-toplevel", repository_root=repository_root
    )
    if returncode != 0:
        return False
    reported = out.decode("utf-8", errors="replace").strip()
    if not reported:
        return False
    try:
        return Path(reported).resolve() == Path(repository_root).resolve()
    except OSError:
        return False


def parse_raw_tree(data: bytes) -> tuple[TreeEntry, ...]:
    """Parse git's raw tree format: repeated `<mode ascii> SP <name bytes> NUL <20 raw sha bytes>`.

    Pure: makes no git call. Raises `GitReadError` on a truncated buffer, a non-ASCII mode or a
    name that is not valid UTF-8 -- never a silent partial parse, which would drop paths from the
    population without any count moving.
    """
    entries: list[TreeEntry] = []
    index = 0
    length = len(data)
    while index < length:
        separator = data.find(b" ", index)
        if separator == -1:
            raise GitReadError("raw tree is truncated: no mode/name separator")
        terminator = data.find(b"\x00", separator + 1)
        if terminator == -1:
            raise GitReadError("raw tree is truncated: no name terminator")
        if terminator + 21 > length:
            raise GitReadError("raw tree is truncated: object id is short")
        try:
            mode = data[index:separator].decode("ascii")
        except UnicodeDecodeError as exc:
            raise GitReadError("raw tree carries a non-ASCII mode") from exc
        try:
            name = data[separator + 1 : terminator].decode("utf-8")
        except UnicodeDecodeError as exc:
            raise GitReadError("raw tree carries a name that is not valid UTF-8") from exc
        entries.append(
            TreeEntry(mode=mode, name=name, object_id=data[terminator + 1 : terminator + 21].hex())
        )
        index = terminator + 21
    return tuple(entries)


def read_commit(commit: str, *, repository_root: Path) -> dict:
    """Return `{"tree", "parents", "subject", "committer_epoch"}` for a commit by full SHA.

    `committer_epoch` is the committer header's epoch seconds, as an `int`, parsed from the same
    commit object bytes (plan 26-11). It is `None` when the header is absent or its epoch field
    does not parse; that case never raises.
    """
    _require_object_name(commit)
    returncode, out, stderr = _run_git(
        "cat-file", "commit", commit, repository_root=repository_root
    )
    if returncode != 0:
        raise GitReadError(
            f"cat-file commit {commit} failed",
            verb="cat-file",
            returncode=returncode,
            stderr=stderr,
        )
    text = out.decode("utf-8", errors="replace")
    header, _blank, message = text.partition("\n\n")
    tree: str | None = None
    parents: list[str] = []
    committer_epoch: int | None = None
    for line in header.splitlines():
        if line.startswith("tree "):
            tree = line[5:].strip()
        elif line.startswith("parent "):
            parents.append(line[7:].strip())
        elif line.startswith("committer "):
            fields = line.split()
            if len(fields) >= 3:
                try:
                    committer_epoch = int(fields[-2])
                except ValueError:
                    committer_epoch = None
    if tree is None:
        raise GitReadError(f"commit {commit} carries no tree header", verb="cat-file")
    subject = ""
    for line in message.splitlines():
        if line.strip():
            subject = line.strip()
            break
    return {
        "tree": tree,
        "parents": tuple(parents),
        "subject": subject,
        "committer_epoch": committer_epoch,
    }


def read_tree(tree: str, *, repository_root: Path) -> tuple[TreeEntry, ...]:
    """Read one tree object raw and parse it. `cat-file tree` writes the raw object to stdout."""
    _require_object_name(tree)
    returncode, out, stderr = _run_git("cat-file", "tree", tree, repository_root=repository_root)
    if returncode != 0:
        raise GitReadError(
            f"cat-file tree {tree} failed",
            verb="cat-file",
            returncode=returncode,
            stderr=stderr,
        )
    return parse_raw_tree(out)


def _read_tree_cached(
    tree: str, *, repository_root: Path, cache: dict[str, tuple[TreeEntry, ...]]
) -> tuple[TreeEntry, ...]:
    """One invocation's tree cache. A tree object is immutable under its own object id, so this
    cannot serve a stale answer within the walk that owns the cache."""
    if tree not in cache:
        cache[tree] = read_tree(tree, repository_root=repository_root)
    return cache[tree]


def walk_blobs(commit: str, *, repository_root: Path) -> dict[str, tuple[str, str]]:
    """Map every blob path at `commit` (POSIX, `/`-joined) to `(mode, blob)`.

    Built from `cat-file` alone: a recursive listing verb is deliberately not admitted.
    """
    root_tree = read_commit(commit, repository_root=repository_root)["tree"]
    cache: dict[str, tuple[TreeEntry, ...]] = {}
    blobs: dict[str, tuple[str, str]] = {}
    stack: list[tuple[str, str]] = [(root_tree, "")]
    while stack:
        tree, prefix = stack.pop()
        for entry in _read_tree_cached(tree, repository_root=repository_root, cache=cache):
            path = f"{prefix}{entry.name}"
            if entry.mode == TREE_MODE:
                stack.append((entry.object_id, f"{path}/"))
            else:
                blobs[path] = (entry.mode, entry.object_id)
    return blobs


def _difference(status: str, *, base: TreeEntry | None, target: TreeEntry | None) -> dict:
    present = target if target is not None else base
    assert present is not None  # one side is always present at a differing path
    return {
        "status": status,
        "base_blob": None if base is None else base.object_id,
        "target_blob": None if target is None else target.object_id,
        "mode": present.mode,
    }


def _diff_trees(
    base_tree: str | None,
    target_tree: str | None,
    prefix: str,
    *,
    repository_root: Path,
    cache: dict[str, tuple[TreeEntry, ...]],
    out: dict[str, dict],
) -> None:
    base_entries: dict[str, TreeEntry] = {}
    target_entries: dict[str, TreeEntry] = {}
    if base_tree is not None:
        base_entries = {
            entry.name: entry
            for entry in _read_tree_cached(base_tree, repository_root=repository_root, cache=cache)
        }
    if target_tree is not None:
        target_entries = {
            entry.name: entry
            for entry in _read_tree_cached(
                target_tree, repository_root=repository_root, cache=cache
            )
        }
    for name in sorted(set(base_entries) | set(target_entries)):
        base = base_entries.get(name)
        target = target_entries.get(name)
        if (
            base is not None
            and target is not None
            and base.object_id == target.object_id
            and base.mode == target.mode
        ):
            # An identical subtree or blob on both sides: never descended into.
            continue
        path = f"{prefix}{name}"
        base_is_tree = base is not None and base.mode == TREE_MODE
        target_is_tree = target is not None and target.mode == TREE_MODE
        if base_is_tree or target_is_tree:
            _diff_trees(
                base.object_id if base_is_tree and base is not None else None,
                target.object_id if target_is_tree and target is not None else None,
                f"{path}/",
                repository_root=repository_root,
                cache=cache,
                out=out,
            )
            # A path that is a blob on one side and a directory on the other still carries its
            # own blob-level change.
            if base is not None and not base_is_tree:
                out[path] = _difference("DELETED", base=base, target=None)
            if target is not None and not target_is_tree:
                out[path] = _difference("ADDED", base=None, target=target)
            continue
        if base is None:
            out[path] = _difference("ADDED", base=None, target=target)
        elif target is None:
            out[path] = _difference("DELETED", base=base, target=None)
        else:
            out[path] = _difference("MODIFIED", base=base, target=target)


def diff_tree_blobs(base_commit: str, target_commit: str, *, repository_root: Path) -> dict:
    """Map each differing blob path to `{"status", "base_blob", "target_blob", "mode"}`.

    Walks both trees in parallel and never descends into a subtree whose object id is identical on
    both sides -- the net diff of two commits, computed from committed objects only.
    """
    base_tree = read_commit(base_commit, repository_root=repository_root)["tree"]
    target_tree = read_commit(target_commit, repository_root=repository_root)["tree"]
    cache: dict[str, tuple[TreeEntry, ...]] = {}
    differences: dict[str, dict] = {}
    _diff_trees(
        base_tree,
        target_tree,
        "",
        repository_root=repository_root,
        cache=cache,
        out=differences,
    )
    return differences


def read_blob_bytes(blob: str, *, repository_root: Path) -> bytes:
    """Return a blob's committed bytes, addressed by its own full object id."""
    _require_object_name(blob)
    returncode, out, stderr = _run_git("cat-file", "blob", blob, repository_root=repository_root)
    if returncode != 0:
        raise GitReadError(
            f"cat-file blob {blob} failed",
            verb="cat-file",
            returncode=returncode,
            stderr=stderr,
        )
    return out


def resolve_ref(refname: str, *, repository_root: Path) -> str | None:
    """Resolve a full `refs/...` name to its object id, requiring an exact single match.

    Returns `None` when no ref matches; raises `GitReadError` when more than one does, because an
    ambiguous ref pin is not a pin.
    """
    _require_refname(refname)
    returncode, out, stderr = _run_git(
        "for-each-ref", "--format=%(objectname)", refname, repository_root=repository_root
    )
    if returncode != 0:
        raise GitReadError(
            f"for-each-ref {refname} failed",
            verb="for-each-ref",
            returncode=returncode,
            stderr=stderr,
        )
    lines = [
        line.strip() for line in out.decode("utf-8", errors="replace").splitlines() if line.strip()
    ]
    if not lines:
        return None
    if len(lines) > 1:
        raise GitReadError(
            f"refname {refname!r} matched {len(lines)} refs; exactly one is required",
            verb="for-each-ref",
            returncode=returncode,
        )
    return lines[0]


def is_ancestor(ancestor: str, descendant: str, *, repository_root: Path) -> bool:
    """`merge-base --is-ancestor`: return code 0 is true, 1 is false, anything else raises."""
    _require_object_name(ancestor)
    _require_object_name(descendant)
    returncode, _out, stderr = _run_git(
        "merge-base",
        "--is-ancestor",
        ancestor,
        descendant,
        repository_root=repository_root,
    )
    if returncode == 0:
        return True
    if returncode == 1:
        return False
    raise GitReadError(
        f"merge-base --is-ancestor {ancestor} {descendant} failed",
        verb="merge-base",
        returncode=returncode,
        stderr=stderr,
    )


def merge_base(first: str, second: str, *, repository_root: Path) -> str:
    """Return the best common ancestor of two commits addressed by full SHA."""
    _require_object_name(first)
    _require_object_name(second)
    returncode, out, stderr = _run_git(
        "merge-base", first, second, repository_root=repository_root
    )
    if returncode != 0:
        raise GitReadError(
            f"merge-base {first} {second} failed",
            verb="merge-base",
            returncode=returncode,
            stderr=stderr,
        )
    reported = out.decode("utf-8", errors="replace").strip()
    if not reported:
        raise GitReadError(
            f"merge-base {first} {second} reported no commit",
            verb="merge-base",
            returncode=returncode,
        )
    return reported


def resolve_head_commit(*, repository_root: Path) -> str:
    """Resolve HEAD to a commit id. `HEAD` is a module literal here, never a caller-supplied
    object name, so it never passes through `_require_object_name`'s refusal."""
    returncode, out, stderr = _run_git(
        "rev-parse", "--verify", "HEAD^{commit}", repository_root=repository_root
    )
    if returncode != 0:
        raise GitReadError(
            "rev-parse --verify HEAD^{commit} failed",
            verb="rev-parse",
            returncode=returncode,
            stderr=stderr,
        )
    return out.decode("utf-8", errors="replace").strip()


def resolve_git_dirs(*, repository_root: Path) -> dict:
    """Return `{"git_dir", "git_common_dir"}` as absolute paths, resolved against the root.

    In a linked worktree the two differ, which is what a later read-only proof needs in order to
    read the right reflog file without a `reflog` verb.
    """
    resolved: dict[str, str] = {}
    for key, option in (("git_dir", "--git-dir"), ("git_common_dir", "--git-common-dir")):
        returncode, out, stderr = _run_git("rev-parse", option, repository_root=repository_root)
        if returncode != 0:
            raise GitReadError(
                f"rev-parse {option} failed",
                verb="rev-parse",
                returncode=returncode,
                stderr=stderr,
            )
        reported = out.decode("utf-8", errors="replace").strip()
        if not reported:
            raise GitReadError(f"rev-parse {option} reported nothing", verb="rev-parse")
        resolved[key] = str((Path(repository_root) / reported).resolve())
    return resolved
