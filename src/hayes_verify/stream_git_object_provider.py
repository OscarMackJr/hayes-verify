"""The single deliberately-impure Phase 7 module: a read-only git object provider.

Every git read in Phases 7-9 goes through this file (D7-09). It is a new sibling module to
`src/hayes_verify/aa4_git_object_provider.py`, not an edit of it: that module stays byte-unchanged
(D7-10), because its docstring, its five named gates, and its CR-02/CR-03 controls were all
written around a fixed `BINDING_SOURCE_REF = "HEAD"`, and four shipped tests depend on it exactly
as it is. This module carries the same three capability controls copied verbatim -- not by
reference -- and adds the one deliberate, named widening this phase's own anchor-status field
needs.

Every verb this module can execute is read-only, drawn from a four-element allowlist (`cat-file`,
`rev-parse`, `for-each-ref`, `merge-base`) checked before `subprocess.run` is ever reached
(mirrors D2-08). This is not hygiene: this worktree carries ~248 untracked paths and 7 modified
tracked paths of unrelated Wave 2D work (T-1-11), and a `checkout`, `reset`, `clean`, or `stash`
verb reaching `subprocess.run` here would destroy that work irrecoverably. The allowlist is a
whitelist, never a denylist -- refusing everything not named, rather than naming a few
destructive verbs to block.

**The deliberate deviation from the Phase 2 module's three verbs, argued here rather than
smuggled.** Two verbs are added and one is dropped, relative to `aa4_git_object_provider.py`'s
three-element tuple (`cat-file`, `rev-parse`, and the dirty-check verb this module drops --
named explicitly two paragraphs below):

    - `for-each-ref` is ADDED. Read-only: it enumerates refs and cannot create, move, or delete
      one. D7-02's `reachable_from_ref` field cannot be produced by `cat-file` or `rev-parse`
      alone.
    - `merge-base` is ADDED. Read-only: `--is-ancestor` computes and returns an exit code,
      touching neither the index nor the working tree. D7-02's `is_ancestor_of_head` field needs
      it.
    - `status` is DROPPED. Phase 7 performs no dirty check, and `status` is the exact verb the
      Phase 2 code review (CR-03) measured as executing an arbitrary program under
      `core.fsmonitor`, reaching destructive power over the Wave 2D paths without any refused
      verb ever being requested and without `UnsupportedGitVerbError` ever being raised. Removing
      a verb the phase does not need is the same whitelist discipline that admits only the two it
      does.
    - `worktree` is deliberately NOT added, even though D7-02's `anchoring_worktree` field would
      otherwise need it. `worktree` is a verb family containing `add` and `remove` as
      subcommands; admitting it would bound the verb name without bounding the capability --
      precisely the CR-03 lesson `aa4_git_object_provider.py`'s own docstring records. The
      anchoring worktree's identity is pinned instead in `schemas/stream_manifest.json`, with its
      own measurement date, rather than derived by this module.

**The three capability controls, copied verbatim from `aa4_git_object_provider.py`:**

    1. `ALLOWED_GIT_ENV_NAMES` -- the child git receives only the environment variables named
       there. This closes `GIT_DIR`/`GIT_WORK_TREE`, which silently override `-C`, and
       `GIT_CONFIG_*`, `GIT_EXEC_PATH`, and every other ambient redirect. A whitelist, never a
       denylist, same philosophy as `ALLOWED_GIT_VERBS`.
    2. `GIT_CONFIG_OVERRIDES` -- passed as `-c` before the verb, which outranks every
       configuration file, so a `core.fsmonitor` in a user or repository config cannot reach the
       child either.
    3. `repository_root_confirmed` -- defence in depth behind (1): the child git must agree that
       its toplevel *is* the root this provider was constructed with, or every field falls back to
       its could-not-verify default instead of a resolved value.

`tests/test_stream_git_object_provider.py` names the gate for each control:
`::test_allowed_verbs_are_exactly_the_four_read_only_verbs`,
`::test_malformed_object_name_is_refused_before_subprocess_is_reached`,
`::test_the_child_git_environment_is_rebuilt_from_the_allowlist`,
`::test_the_config_overrides_are_the_seven_the_phase_two_module_carries`,
`::test_the_provider_never_memoizes_git_results`. Two further behavioural gates over a real decoy
repository -- `::test_ambient_git_dir_cannot_redirect_the_stream_read` and
`::test_injected_fsmonitor_config_cannot_execute_a_program` -- and the confinement-failure gate
`::test_confinement_failure_yields_a_governed_read_never_a_payload` are created by plan 07-03,
which lands the real-git half of this module's fixture suite.

**The OID guard, new in this module (RESEARCH.md Pitfall 1).** Every caller-supplied object name
that reaches `_run_git`'s argv is validated against `OBJECT_NAME_PATTERN` first via
`_require_object_name`. Citation strings in this phase originate from parsed artifact content, not
from a hardcoded literal, so this is a genuine untrusted-input boundary (ASVS V5): a leading `-`
would otherwise reach git's own option parser (measured this session: `git cat-file -t
"--upload-pack=x"` exits 129, `error: unknown option`), a materially different failure shape from
a not-found object (exit 128) that a NOT_FOUND classification would misdescribe.
`resolve_object` catches `MalformedObjectNameError` and reports `resolution_state`
`"MALFORMED"` -- the raise is the capability boundary, the catch is the D-05 classify-never-raise
seam, exactly as `UnsupportedGitVerbError` is raised at the boundary and caught downstream.

No result is memoized anywhere in this module. A cached reachability answer would report a stale
anchor, which is the one fact D7-02 exists to keep current.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
from pathlib import Path
from typing import Final

REPOSITORY_ROOT: Final[Path] = Path(__file__).resolve().parents[2]

# A whitelist, never a denylist -- four read-only verbs, argued individually above. `status` is
# deliberately absent (dropped from the Phase 2 tuple); `worktree` is deliberately never admitted.
ALLOWED_GIT_VERBS: Final[frozenset[str]] = frozenset(
    {"cat-file", "rev-parse", "for-each-ref", "merge-base"}
)

# Copied verbatim from src/hayes_verify/aa4_git_object_provider.py (D7-10). These names are what
# git needs to run at all: an executable search path, a temp directory, and on Windows the system
# root and comspec. HOME/USERPROFILE are admitted so git can find the user's configuration --
# which is fine, because GIT_CONFIG_OVERRIDES below outranks every config file.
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

# Copied verbatim from src/hayes_verify/aa4_git_object_provider.py (D7-10). Passed as `-c
# <setting>` before the verb, which outranks every configuration file. Each entry closes a way an
# allowlisted read-only verb can be made to execute a program (CR-03).
GIT_CONFIG_OVERRIDES: Final[tuple[str, ...]] = (
    "core.fsmonitor=false",
    "core.hooksPath=hayes-verify-hooks-intentionally-absent",
    "core.pager=cat",
    "core.askPass=",
    "core.sshCommand=false",
    "credential.helper=",
    "protocol.ext.allow=never",
)

GIT_SUBPROCESS_TIMEOUT_SECONDS: Final[int] = 30

# git's own minimum abbreviation length is 4 hex characters; 40 is a full SHA-1 object name.
OBJECT_NAME_PATTERN: Final[str] = r"^[0-9a-f]{4,40}$"
_OBJECT_NAME_RE: Final[re.Pattern[str]] = re.compile(OBJECT_NAME_PATTERN)

REPOSITORY_CONFINEMENT_FAILED: Final[str] = "REPOSITORY_CONFINEMENT_FAILED"
MALFORMED_OBJECT_NAME: Final[str] = "MALFORMED_OBJECT_NAME"


class UnsupportedGitVerbError(RuntimeError):
    """Raised -- never swallowed -- when a verb outside `ALLOWED_GIT_VERBS` is requested.

    Raising here is deliberate: this is a programming error at the capability boundary, not a
    governance condition, so D-05's "never raise" rule does not apply to it. Mirrors
    `aa4_git_object_provider.py`'s identically-named exception exactly.
    """


class MalformedObjectNameError(ValueError):
    """Raised -- never swallowed -- when a candidate object name does not match
    `OBJECT_NAME_PATTERN`.

    Raising here is the capability boundary: the raise keeps a leading-dash or otherwise
    malformed string out of `subprocess.run`'s argv entirely. `resolve_object` is the D-05
    classify-never-raise seam that catches it and reports `resolution_state: "MALFORMED"`.
    """


def _require_object_name(candidate: str) -> str:
    """Refuse a caller-supplied object name before it reaches `_run_git`'s argv.

    This is the phase's one genuine untrusted-input boundary (ASVS V5): citation strings
    originate from parsed artifact content, not from a hardcoded literal. A string that does not
    fully match `OBJECT_NAME_PATTERN` is refused here, before `subprocess.run` is ever reached --
    a leading `-` would otherwise be read by git's own option parser (exit 129) rather than its
    object resolver (exit 128), a materially different failure shape.
    """
    if not _OBJECT_NAME_RE.fullmatch(candidate):
        raise MalformedObjectNameError(
            f"object name {candidate!r} does not match {OBJECT_NAME_PATTERN!r}"
        )
    return candidate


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
    """Defence in depth behind `ALLOWED_GIT_ENV_NAMES` (CR-02), copied verbatim in shape from
    `aa4_git_object_provider.py`.

    The environment allowlist already denies `GIT_DIR`; this asks the child git where it actually
    is and refuses to proceed unless it names the root this provider was constructed with.
    Returns a bool rather than raising, because a redirected repository is a governance condition
    the read result must carry, not a programming error at the capability boundary.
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


def resolve_object(requested: str, *, repository_root: Path) -> dict:
    """Resolve `requested` (a full or abbreviated object name) against the object store.

    Runs `rev-parse --disambiguate=<requested>` and counts non-empty output lines: 0 lines is
    `NOT_FOUND`, more than 1 is `AMBIGUOUS`, exactly 1 is `RESOLVED` with that line as
    `object_name`. `cat-file -t <object_name>` then supplies `object_type`. A malformed
    `requested` string is refused before either subprocess call is made.
    """
    try:
        _require_object_name(requested)
    except MalformedObjectNameError:
        return {
            "requested": requested,
            "resolution_state": "MALFORMED",
            "object_name": "",
            "object_type": "",
            "match_count": 0,
            "provider_error": MALFORMED_OBJECT_NAME,
        }

    if not repository_root_confirmed(repository_root):
        return {
            "requested": requested,
            "resolution_state": "NOT_FOUND",
            "object_name": "",
            "object_type": "",
            "match_count": 0,
            "provider_error": REPOSITORY_CONFINEMENT_FAILED,
        }

    rc, out, _err = _run_git(
        "rev-parse", f"--disambiguate={requested}", repository_root=repository_root
    )
    lines = [line for line in out.decode("utf-8", errors="replace").splitlines() if line]
    match_count = len(lines)

    if rc != 0 or match_count == 0:
        return {
            "requested": requested,
            "resolution_state": "NOT_FOUND",
            "object_name": "",
            "object_type": "",
            "match_count": match_count,
            "provider_error": None,
        }
    if match_count > 1:
        return {
            "requested": requested,
            "resolution_state": "AMBIGUOUS",
            "object_name": "",
            "object_type": "",
            "match_count": match_count,
            "provider_error": None,
        }

    object_name = lines[0]
    type_rc, type_out, _type_err = _run_git(
        "cat-file", "-t", object_name, repository_root=repository_root
    )
    object_type = type_out.decode("utf-8", errors="replace").strip() if type_rc == 0 else ""

    return {
        "requested": requested,
        "resolution_state": "RESOLVED",
        "object_name": object_name,
        "object_type": object_type,
        "match_count": match_count,
        "provider_error": None,
    }


def read_blob_bytes_at(commit: str, path: str, *, repository_root: Path) -> bytes | None:
    """Read the raw bytes of the blob committed at `<commit>:<path>`, unhashed and unparsed, or
    `None` when absent.

    This is the D7-14 gate's own raw-bytes seam: a fixture test that wants to compute a hash or a
    parse over the pinned object with its own code, rather than trusting the digest `read_blob_at`
    already produced, calls this function directly. `commit` is validated by `_require_object_name`
    before it reaches `_run_git`'s argv, and the whole `<commit>:<path>` argument is placed after a
    `--` separator, exactly as `read_blob_at` (below) does -- this is the one place in this module
    where blob bytes are actually read; `read_blob_at` calls this function rather than duplicating
    the `cat-file` invocation.
    """
    try:
        _require_object_name(commit)
    except MalformedObjectNameError:
        return None

    if not repository_root_confirmed(repository_root):
        return None

    spec = f"{commit}:{path}"
    exists_rc, _exists_out, _exists_err = _run_git(
        "cat-file", "-e", "--", spec, repository_root=repository_root
    )
    if exists_rc != 0:
        return None

    blob_rc, blob_out, _blob_err = _run_git(
        "cat-file", "blob", "--", spec, repository_root=repository_root
    )
    if blob_rc != 0:
        return None

    return blob_out


def read_blob_at(commit: str, path: str, *, repository_root: Path) -> dict:
    """Read the blob committed at `<commit>:<path>`.

    `commit` is validated by `_require_object_name` before it reaches `_run_git`'s argv; `path`
    is not an object name and is passed as written, but the whole `<commit>:<path>` argument is
    placed after a `--` separator so a path beginning with `-` cannot be read as an option either.
    `blob_sha256` is `hashlib.sha256` over the RAW bytes read, never over a re-serialized parse
    (D7-14) -- the module's central claim, "transcribed, not derived," is checkable exactly here.

    The raw-bytes read itself is delegated to `read_blob_bytes_at` above, so there remains exactly
    one place in this module where blob bytes are read; this function adds only the hashing and
    the best-effort JSON parse on top of it.
    """
    result = {
        "commit": commit,
        "path": path,
        "blob_present": False,
        "blob_sha256": "",
        "blob_bytes_length": 0,
        "parsed": None,
        "parse_error": None,
        "provider_error": None,
    }

    try:
        _require_object_name(commit)
    except MalformedObjectNameError:
        result["provider_error"] = MALFORMED_OBJECT_NAME
        return result

    if not repository_root_confirmed(repository_root):
        result["provider_error"] = REPOSITORY_CONFINEMENT_FAILED
        return result

    blob_out = read_blob_bytes_at(commit, path, repository_root=repository_root)
    if blob_out is None:
        return result
    result["blob_present"] = True

    result["blob_sha256"] = hashlib.sha256(blob_out).hexdigest()
    result["blob_bytes_length"] = len(blob_out)

    try:
        result["parsed"] = json.loads(blob_out.decode("utf-8"))
    except Exception as exc:  # noqa: BLE001 -- classify, never propagate (D-05)
        result["parse_error"] = type(exc).__name__
        result["parsed"] = None

    return result


def read_object_bytes(object_name: str, *, repository_root: Path) -> dict:
    """Read a git object addressed directly by object name, rather than by commit-and-path.

    The same raw-bytes-in / sha256-out computation as `read_blob_at`, used for the two blob
    citations addressed only by their own object name (D7-16).
    """
    result = {
        "object_name": object_name,
        "present": False,
        "object_type": "",
        "sha256": "",
        "bytes_length": 0,
        "provider_error": None,
    }

    try:
        _require_object_name(object_name)
    except MalformedObjectNameError:
        result["provider_error"] = MALFORMED_OBJECT_NAME
        return result

    if not repository_root_confirmed(repository_root):
        result["provider_error"] = REPOSITORY_CONFINEMENT_FAILED
        return result

    exists_rc, _exists_out, _exists_err = _run_git(
        "cat-file", "-e", object_name, repository_root=repository_root
    )
    if exists_rc != 0:
        return result
    result["present"] = True

    type_rc, type_out, _type_err = _run_git(
        "cat-file", "-t", object_name, repository_root=repository_root
    )
    if type_rc == 0:
        result["object_type"] = type_out.decode("utf-8", errors="replace").strip()

    # git cat-file requires a <type> argument; use the resolved object_type when known, otherwise
    # fall back to `-p` (pretty-print) which prints any object's raw content.
    if result["object_type"]:
        content_rc, content_out, _content_err = _run_git(
            "cat-file", result["object_type"], object_name, repository_root=repository_root
        )
    else:
        content_rc, content_out, _content_err = _run_git(
            "cat-file", "-p", object_name, repository_root=repository_root
        )
    if content_rc != 0:
        result["present"] = False
        return result

    result["sha256"] = hashlib.sha256(content_out).hexdigest()
    result["bytes_length"] = len(content_out)
    return result


def anchor_status(commit: str, *, repository_root: Path) -> dict:
    """Report whether `commit` is reachable from any ref and whether it is an ancestor of `HEAD`.

    `for-each-ref --contains <commit>` -- empty output means `reachable_from_ref` False, and each
    non-empty line contributes to `containing_refs`. `merge-base --is-ancestor <commit> HEAD` --
    exit 0 means `is_ancestor_of_head` True, exit 1 means False, any other exit sets
    `provider_error` and leaves both fields at their could-not-verify defaults. Does not report
    the anchoring worktree -- see the module docstring and `schemas/stream_manifest.json`'s own
    note for why that half is pinned, not derived, here.
    """
    result = {
        "commit": commit,
        "reachable_from_ref": False,
        "containing_refs": [],
        "is_ancestor_of_head": False,
        "provider_error": None,
    }

    try:
        _require_object_name(commit)
    except MalformedObjectNameError:
        result["provider_error"] = MALFORMED_OBJECT_NAME
        return result

    if not repository_root_confirmed(repository_root):
        result["provider_error"] = REPOSITORY_CONFINEMENT_FAILED
        return result

    ref_rc, ref_out, _ref_err = _run_git(
        "for-each-ref", "--contains", commit, repository_root=repository_root
    )
    if ref_rc != 0:
        result["provider_error"] = "ANCHOR_REF_QUERY_FAILED"
        return result
    containing_refs = [
        line for line in ref_out.decode("utf-8", errors="replace").splitlines() if line
    ]
    result["containing_refs"] = containing_refs
    result["reachable_from_ref"] = bool(containing_refs)

    ancestor_rc, _ancestor_out, _ancestor_err = _run_git(
        "merge-base", "--is-ancestor", commit, "HEAD", repository_root=repository_root
    )
    if ancestor_rc == 0:
        result["is_ancestor_of_head"] = True
    elif ancestor_rc == 1:
        result["is_ancestor_of_head"] = False
    else:
        result["provider_error"] = "ANCHOR_ANCESTOR_QUERY_FAILED"

    return result


class StreamObjectSnapshotProvider:
    """Zero-argument Protocol contract, everything bound at construction (D7-09's shape,
    mirroring `GitObjectSnapshotProvider`).

    `__init__` takes the stream identity, pinned commit, artifact paths, and citations as
    construction arguments -- the Protocol contract itself is zero-argument, so anything the
    provider needs to know must be bound at construction time, not passed at call time.
    """

    def __init__(
        self,
        *,
        stream_id: str,
        commit: str,
        artifact_paths: tuple[str, ...],
        citations: tuple[dict, ...],
        repository_root: Path = REPOSITORY_ROOT,
    ) -> None:
        self._stream_id = stream_id
        self._commit = commit
        self._artifact_paths = artifact_paths
        self._citations = citations
        self._repository_root = repository_root

    def __call__(self) -> dict:
        # No caching, no module-level mutable state of any kind: every call re-executes git
        # fresh, so a reachability answer is never stale (D7-30/D2-03's shared discipline).
        commit_resolution = resolve_object(self._commit, repository_root=self._repository_root)

        artifacts: dict[str, dict] = {}
        for path in self._artifact_paths:
            artifacts[path] = read_blob_at(
                self._commit, path, repository_root=self._repository_root
            )

        citation_results: list[dict] = []
        for citation in self._citations:
            recorded_form = citation["recorded_form"]
            citation_resolution = resolve_object(
                recorded_form, repository_root=self._repository_root
            )
            stated_sha256_field = citation.get("stated_sha256_field")
            computed_sha256 = ""
            if (
                citation_resolution["resolution_state"] == "RESOLVED"
                and citation_resolution["object_type"] == "blob"
            ):
                computed = read_object_bytes(
                    citation_resolution["object_name"],
                    repository_root=self._repository_root,
                )
                computed_sha256 = computed["sha256"]
            citation_results.append(
                {
                    **citation_resolution,
                    "cited_by_field": citation["cited_by_field"],
                    "recorded_form": recorded_form,
                    "stated_sha256": stated_sha256_field,
                    "computed_sha256": computed_sha256,
                }
            )

        anchor = anchor_status(self._commit, repository_root=self._repository_root)

        return {
            "stream_id": self._stream_id,
            "pinned_commit": self._commit,
            "commit_resolution": commit_resolution,
            "artifacts": artifacts,
            "citations": citation_results,
            "anchor": anchor,
            "repository_root_confirmed": repository_root_confirmed(self._repository_root),
        }
