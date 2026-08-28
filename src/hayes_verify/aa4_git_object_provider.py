"""The single deliberately-impure Phase 2 module: a read-only git object provider.

This is the only module in Phase 2 permitted to import `subprocess` (D2-07).
`src/hayes_verify/aa4_live_runtime.py` must never import it -- that module reaches git only
through the injected `GitObjectProvider` Protocol it defines, and plan 02-05's purity gate
asserts exactly that non-import. Isolating the capability here keeps the impure surface to one
auditable file a reviewer can read in full.

Every verb this module can execute is read-only, drawn from a three-element allowlist
(`cat-file`, `rev-parse`, `status`) checked before `subprocess.run` is ever reached (D2-08).
This is not hygiene: this worktree carries ~248 untracked paths and 7 modified tracked paths of
unrelated Wave 2D work (T-1-11), and a `checkout`, `reset`, `clean`, or `stash` verb reaching
`subprocess.run` here would destroy that work irrecoverably. The allowlist is a whitelist, never
a denylist -- refusing everything not named, rather than naming a few destructive verbs to block.

**The verb allowlist bounds the verb, not the capability.** That distinction was an unstated gap
until the phase 02 code review measured it (CR-03): with `core.fsmonitor` set, the allowlisted
`status` verb executes an arbitrary program, reaching exactly the destructive power over the Wave
2D paths that the verb allowlist exists to deny -- without any refused verb being requested and
without `UnsupportedGitVerbError` ever being raised. `GIT_CONFIG_COUNT`/`GIT_CONFIG_KEY_n` inject
that setting from the environment alone, needing no repository or file access.

Three controls therefore bound the capability, not just the verb name:

    1. `ALLOWED_GIT_ENV_NAMES` -- the child git receives only the environment variables named
       there. This closes `GIT_DIR`/`GIT_WORK_TREE`, which silently override `-C` and let the
       frozen tuple be reconstructed from any repository with clean reason codes (CR-02), and
       `GIT_CONFIG_*`, `GIT_EXEC_PATH`, and every other ambient redirect. Same philosophy as
       `ALLOWED_GIT_VERBS`: a whitelist, never a denylist.
    2. `GIT_CONFIG_OVERRIDES` -- passed as `-c` before the verb, which outranks every
       configuration file, so a `core.fsmonitor` in a user or repository config cannot reach the
       child either.
    3. `repository_root_confirmed` -- defence in depth behind (1): the child git must agree that
       its toplevel *is* the root this provider was constructed with, or the snapshot carries a
       governed could-not-verify marker instead of a binding.

`tests/test_aa4_git_object_provider.py` names the gate for each: respectively
`test_ambient_git_dir_cannot_redirect_the_binding`,
`test_injected_fsmonitor_config_cannot_execute_a_program`, and
`test_confinement_failure_yields_a_governed_snapshot_never_a_binding`.

No result is memoized anywhere in this module. A cached `git status --porcelain` result would
report stale cleanliness and defeat D2-03's dirty-check, which exists precisely to observe
current state.
"""

from __future__ import annotations

import json
import os
import subprocess
from pathlib import Path
from typing import Final

REPOSITORY_ROOT: Final[Path] = Path(__file__).resolve().parents[2]

ALLOWED_GIT_VERBS: Final[frozenset[str]] = frozenset({"cat-file", "rev-parse", "status"})
BINDING_SOURCE_REF: Final[str] = "HEAD"
DEFAULT_BINDING_ARTIFACT_PATH: Final[str] = "schemas/aa4_ctrl039_target_binding.json"

# A whitelist, never a denylist -- the same discipline ALLOWED_GIT_VERBS applies to verbs, applied
# to the environment (CR-02). A denylist here would have to enumerate GIT_DIR, GIT_WORK_TREE,
# GIT_INDEX_FILE, GIT_COMMON_DIR, GIT_NAMESPACE, GIT_OBJECT_DIRECTORY,
# GIT_ALTERNATE_OBJECT_DIRECTORIES, GIT_CEILING_DIRECTORIES, GIT_EXEC_PATH, and the GIT_CONFIG_*
# triple, and would silently admit the next such variable git adds.
#
# These names are what git needs to run at all: an executable search path, a temp directory, and
# on Windows the system root and comspec. HOME/USERPROFILE are admitted so git can find the user's
# configuration -- which is fine, because GIT_CONFIG_OVERRIDES below outranks every config file.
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

# Passed as `-c <setting>` before the verb, which outranks every configuration file. Each entry
# closes a way an allowlisted read-only verb can be made to execute a program (CR-03).
GIT_CONFIG_OVERRIDES: Final[tuple[str, ...]] = (
    "core.fsmonitor=false",
    "core.hooksPath=hayes-verify-hooks-intentionally-absent",
    "core.pager=cat",
    "core.askPass=",
    "core.sshCommand=false",
    "credential.helper=",
    "protocol.ext.allow=never",
)

# A blocked git invocation is a could-not-verify condition with no governed stop of its own:
# RUNTIME_GIT_OBJECT_PROVIDER_UNAVAILABLE covers a provider that *raises*, not one that never
# returns. `subprocess.TimeoutExpired` propagates to the consuming seam and becomes exactly that
# tier-1 stop. Index-lock contention is a live possibility in this deliberately-dirty worktree.
GIT_SUBPROCESS_TIMEOUT_SECONDS: Final[int] = 30

# Reported through `committed_blob_parse_error` when the child git does not agree that its
# toplevel is this provider's repository root. The snapshot's other fields are then the
# could-not-verify defaults, so `reconstruct_frozen_target_binding` emits a governed stop rather
# than a binding.
REPOSITORY_CONFINEMENT_FAILED: Final[str] = "REPOSITORY_CONFINEMENT_FAILED"


class UnsupportedGitVerbError(RuntimeError):
    """Raised -- never swallowed -- when a verb outside `ALLOWED_GIT_VERBS` is requested.

    Raising here is deliberate: this is a programming error at the capability boundary, not a
    governance condition, so D-05's "never raise" rule does not apply to it. The consuming seam
    in `aa4_live_runtime.py` catches every provider exception and converts it to
    `RUNTIME_GIT_OBJECT_PROVIDER_UNAVAILABLE`, so a refusal still surfaces as a governed stop
    rather than an ungoverned crash.
    """


def _git_env() -> dict[str, str]:
    """The child git's entire environment, rebuilt from `ALLOWED_GIT_ENV_NAMES` rather than
    inherited and filtered. Nothing outside that allowlist reaches git."""
    env = {name: value for name, value in os.environ.items() if name in ALLOWED_GIT_ENV_NAMES}
    env["GIT_CONFIG_NOSYSTEM"] = "1"
    env["GIT_TERMINAL_PROMPT"] = "0"
    return env


def _run_git(verb: str, *args: str, repository_root: Path) -> tuple[int, bytes, str]:
    if verb not in ALLOWED_GIT_VERBS:
        raise UnsupportedGitVerbError(
            f"git verb {verb!r} is not on the read-only allowlist "
            f"{sorted(ALLOWED_GIT_VERBS)!r}"
        )
    config_args: list[str] = []
    for override in GIT_CONFIG_OVERRIDES:
        config_args += ["-c", override]
    cp = subprocess.run(
        # `-c` must precede the verb. The verb allowlist check above stays exactly where it was:
        # this bounds what an allowlisted verb can do, it does not widen what may be requested.
        ["git", "-C", str(repository_root), *config_args, verb, *args],
        capture_output=True,
        check=False,
        env=_git_env(),
        timeout=GIT_SUBPROCESS_TIMEOUT_SECONDS,
    )
    return cp.returncode, cp.stdout, cp.stderr.decode("utf-8", errors="replace")


def repository_root_confirmed(repository_root: Path) -> bool:
    """Defence in depth behind `ALLOWED_GIT_ENV_NAMES` (CR-02).

    The environment allowlist already denies `GIT_DIR`; this asks the child git where it actually
    is and refuses to proceed unless it names the root this provider was constructed with. Returns
    a bool rather than raising, because a redirected repository is a governance condition the
    snapshot must carry, not a programming error at the capability boundary.
    """
    rc, out, _err = _run_git("rev-parse", "--show-toplevel", repository_root=repository_root)
    if rc != 0:
        return False
    reported = out.decode("utf-8", errors="replace").strip()
    if not reported:
        return False
    try:
        return Path(reported).resolve() == Path(repository_root).resolve()
    except OSError:
        return False


def read_head_revision(repository_root: Path) -> str:
    rc, out, _err = _run_git("rev-parse", "HEAD", repository_root=repository_root)
    if rc != 0:
        return ""
    return out.decode("utf-8").strip()


def committed_blob_exists(path: str, repository_root: Path) -> bool:
    rc, _out, _err = _run_git(
        "cat-file", "-e", f"{BINDING_SOURCE_REF}:{path}", repository_root=repository_root
    )
    return rc == 0


def read_committed_blob_bytes(path: str, repository_root: Path) -> bytes | None:
    rc, out, _err = _run_git(
        "cat-file", "blob", f"{BINDING_SOURCE_REF}:{path}", repository_root=repository_root
    )
    if rc != 0:
        return None
    return out


def worktree_matches_head(path: str, repository_root: Path) -> bool:
    # Dirty-check only: `git status --porcelain` returns empty output at exit 0 for a
    # nonexistent or gitignored path exactly as it does for a clean tracked one. This is why
    # `committed_blob_exists` is a separate call and why both appear in the returned contract.
    rc, out, _err = _run_git(
        "status", "--porcelain", "--", path, repository_root=repository_root
    )
    if rc != 0:
        return False
    return not out.decode("utf-8", errors="replace").strip()


class GitObjectSnapshotProvider:
    """Implements the `GitObjectProvider` Protocol `aa4_live_runtime.py` consumes.

    `__init__` takes the artifact path and repository root as construction arguments -- the
    Protocol contract itself is zero-argument, so anything the provider needs to know must be
    bound at construction time, not passed at call time.
    """

    def __init__(
        self,
        artifact_path: str = DEFAULT_BINDING_ARTIFACT_PATH,
        repository_root: Path = REPOSITORY_ROOT,
    ) -> None:
        self._artifact_path = artifact_path
        self._repository_root = repository_root

    def __call__(self) -> dict:
        # No caching, no module-level mutable state of any kind: every call re-executes git
        # fresh, so a dirty-check always observes current state (D2-03).
        if not repository_root_confirmed(self._repository_root):
            # Could-not-verify defaults across the board, and the confinement marker in the
            # parse-error field. `reconstruct_frozen_target_binding` reads
            # `committed_blob_present is not True` and emits
            # RUNTIME_BINDING_ARTIFACT_ABSENT_FROM_HEAD -- a tier-1 governed stop -- so a
            # redirected repository can never produce a binding, let alone a clean one. The seven
            # keys are unchanged; the contract does not widen.
            return {
                "artifact_path": self._artifact_path,
                "artifact_source_ref": BINDING_SOURCE_REF,
                "head_revision": "",
                "committed_blob_present": False,
                "committed_blob_parsed": None,
                "committed_blob_parse_error": REPOSITORY_CONFINEMENT_FAILED,
                "worktree_matches_head": False,
            }

        head_revision = read_head_revision(self._repository_root)
        committed_present = committed_blob_exists(self._artifact_path, self._repository_root)
        blob_bytes = read_committed_blob_bytes(self._artifact_path, self._repository_root)

        committed_parsed: dict | None = None
        committed_parse_error: str | None = None
        if blob_bytes is not None:
            try:
                committed_parsed = json.loads(blob_bytes.decode("utf-8"))
            except Exception as exc:  # noqa: BLE001 -- classify, never propagate (D-05)
                committed_parse_error = type(exc).__name__
                committed_parsed = None

        matches_head = worktree_matches_head(self._artifact_path, self._repository_root)

        return {
            "artifact_path": self._artifact_path,
            "artifact_source_ref": BINDING_SOURCE_REF,
            "head_revision": head_revision,
            "committed_blob_present": committed_present,
            "committed_blob_parsed": committed_parsed,
            "committed_blob_parse_error": committed_parse_error,
            "worktree_matches_head": matches_head,
        }
