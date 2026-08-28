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

No result is memoized anywhere in this module. A cached `git status --porcelain` result would
report stale cleanliness and defeat D2-03's dirty-check, which exists precisely to observe
current state.
"""

from __future__ import annotations

import json
import subprocess
from pathlib import Path
from typing import Final

REPOSITORY_ROOT: Final[Path] = Path(__file__).resolve().parents[2]

ALLOWED_GIT_VERBS: Final[frozenset[str]] = frozenset({"cat-file", "rev-parse", "status"})
BINDING_SOURCE_REF: Final[str] = "HEAD"
DEFAULT_BINDING_ARTIFACT_PATH: Final[str] = "schemas/aa4_ctrl039_target_binding.json"


class UnsupportedGitVerbError(RuntimeError):
    """Raised -- never swallowed -- when a verb outside `ALLOWED_GIT_VERBS` is requested.

    Raising here is deliberate: this is a programming error at the capability boundary, not a
    governance condition, so D-05's "never raise" rule does not apply to it. The consuming seam
    in `aa4_live_runtime.py` catches every provider exception and converts it to
    `RUNTIME_GIT_OBJECT_PROVIDER_UNAVAILABLE`, so a refusal still surfaces as a governed stop
    rather than an ungoverned crash.
    """


def _run_git(verb: str, *args: str, repository_root: Path) -> tuple[int, bytes, str]:
    if verb not in ALLOWED_GIT_VERBS:
        raise UnsupportedGitVerbError(
            f"git verb {verb!r} is not on the read-only allowlist "
            f"{sorted(ALLOWED_GIT_VERBS)!r}"
        )
    cp = subprocess.run(
        ["git", "-C", str(repository_root), verb, *args],
        capture_output=True,
        check=False,
    )
    return cp.returncode, cp.stdout, cp.stderr.decode("utf-8", errors="replace")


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
