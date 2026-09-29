"""TRANSPORT-01's live repository-evidence seam: reads commit -> tree -> blobs at one pinned
commit SHA over the live GitHub transport, and never resolves a branch or ref.

Fits `hayes_verify.demo1a_evidence_acquisition.RepositoryEvidenceProvider`'s envelope exactly
(`{"records", "missing_paths", "read_error", "commit_sha"}`), mirroring
`demo1a_repository_evidence_provider.py`'s record builder and never-raise `__call__` shape, but
differing at the `live_github_api:` source and the commit -> tree -> blob acquisition method
(D30-04 pattern map). Per Pitfall 2 (30-RESEARCH.md): every HTTP and body condition is classified
by `demo1b_github_transport`'s typed reads (`read_commit`/`read_tree`/`read_blob`) into a named
`read_error` string before the last-layer catch below is ever reached -- that catch exists only
for a raised `TransportRefusedError` and, as the very last layer, any other exception, never as
the sole classification mechanism.

The first `read_error` anywhere along the walk returns the failure envelope with no partial
records and no missing paths (TRANSPORT-05): a truncated tree listing is never read as absence.

Import allowlist: `__future__`, `hashlib`, `re`, `typing`, and `from hayes_verify import
demo1b_github_transport`, reading only `REPOSITORY_OWNER`, `REPOSITORY_NAME`, `read_commit`,
`read_tree`, `read_blob`, `TransportRefusedError`, `Fetch`. No `os`, `json`, `socket`, `http`,
`urllib`, or any other `hayes_verify` module.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1b_live_repository_evidence_provider.py
"""

from __future__ import annotations

import hashlib
import re
from typing import Final

from hayes_verify import demo1b_github_transport

LIVE_SOURCE_PREFIX: Final[str] = "live_github_api:"
REPOSITORY_EVIDENCE_SOURCE_CLASS: Final[str] = "EMS_REPOSITORY_EVIDENCE"
REPOSITORY_ACQUISITION_METHOD: Final[str] = "LIVE_GITHUB_COMMIT_TREE_BLOB_READ"
REPOSITORY_EVIDENCE_RECORD_ID_START: Final[int] = 1

_FULL_SHA_RE: Final[re.Pattern[str]] = re.compile(r"[0-9a-f]{40}")


class LiveRepositoryEvidencePreconditionError(ValueError):
    """Raised -- never swallowed -- at construction for a malformed caller argument: a
    `commit_sha` not fullmatching `[0-9a-f]{40}` (never a ref or a short sha), an
    `acquisition_paths` that is not a tuple, an empty tuple, a non-`str` or empty path, a
    duplicate, a path beginning `/`, containing `\\` or `\\x00`, or having a `""`, `.` or `..`
    segment. A programming error at the boundary, not a governance condition; the consuming
    orchestrator converts any provider exception into a governed stop.
    """


def _validate_commit_sha(commit_sha: object) -> str:
    if not isinstance(commit_sha, str) or not _FULL_SHA_RE.fullmatch(commit_sha):
        raise LiveRepositoryEvidencePreconditionError(
            f"commit_sha must be a full 40-hex lowercase sha, never a ref: {commit_sha!r}"
        )
    return commit_sha


def _validate_acquisition_paths(acquisition_paths: object) -> tuple[str, ...]:
    if not isinstance(acquisition_paths, tuple):
        raise LiveRepositoryEvidencePreconditionError(
            f"acquisition_paths must be a tuple, got {type(acquisition_paths).__name__}"
        )
    if not acquisition_paths:
        raise LiveRepositoryEvidencePreconditionError("acquisition_paths must not be empty")
    seen: set[str] = set()
    for path in acquisition_paths:
        if not isinstance(path, str) or not path:
            raise LiveRepositoryEvidencePreconditionError(
                f"acquisition path must be a non-empty str, got {path!r}"
            )
        if path in seen:
            raise LiveRepositoryEvidencePreconditionError(f"duplicate acquisition path: {path!r}")
        seen.add(path)
        if path.startswith("/"):
            raise LiveRepositoryEvidencePreconditionError(
                f"acquisition path must not begin with '/': {path!r}"
            )
        if "\\" in path or "\x00" in path:
            raise LiveRepositoryEvidencePreconditionError(
                f"acquisition path carries a forbidden character: {path!r}"
            )
        for segment in path.split("/"):
            if segment in ("", ".", ".."):
                raise LiveRepositoryEvidencePreconditionError(
                    f"acquisition path carries a malformed segment: {path!r}"
                )
    return acquisition_paths


def build_live_repository_evidence_record(
    *,
    commit_sha: str,
    path: str,
    blob_bytes: bytes,
    evidence_record_id: str,
    recorded_at_utc: str,
) -> dict:
    """Assemble one six-key evidence record from bytes already read.

    A pure builder: it takes the blob's bytes as a parameter, so it holds no read capability of
    its own -- the read stays in `LiveRepositoryEvidenceSource.__call__`. `content_sha256` is
    recomputed from exactly these bytes, never read from any GitHub-declared field.
    """
    source = (
        f"{LIVE_SOURCE_PREFIX}{demo1b_github_transport.REPOSITORY_OWNER}/"
        f"{demo1b_github_transport.REPOSITORY_NAME}@{commit_sha}:{path}"
    )
    digest = hashlib.sha256(blob_bytes).hexdigest()
    return {
        "evidence_record_id": evidence_record_id,
        "evidence_source_class": REPOSITORY_EVIDENCE_SOURCE_CLASS,
        "source": source,
        "acquisition_method": REPOSITORY_ACQUISITION_METHOD,
        "recorded_at_utc": recorded_at_utc,
        "content_sha256": digest,
    }


class LiveRepositoryEvidenceSource:
    """`__call__(self) -> dict` seam: commit -> tree -> blobs at one pinned commit, never a
    branch or ref.

    Every capability (the injected `fetch`, the pinned `commit_sha`, the declared
    `acquisition_paths`) is bound at `__init__` time; `__call__` takes only `self` --
    `test_the_seam_call_signature_is_zero_argument` is the enforcing check.

    Never raises: `__call__` returns
    `{"records": (), "missing_paths": (), "read_error": "<cause>", "commit_sha": ...}` on any
    classified failure -- `test_the_seam_never_raises_for_any_classified_failure` is the
    enforcing check. The first `read_error` anywhere along the commit -> tree -> blob walk
    returns that failure envelope with no partial records and no missing paths (TRANSPORT-05).
    """

    def __init__(
        self,
        *,
        fetch: demo1b_github_transport.Fetch,
        commit_sha: str,
        acquisition_paths: tuple[str, ...],
    ) -> None:
        self._fetch = fetch
        self._commit_sha = _validate_commit_sha(commit_sha)
        self._acquisition_paths = _validate_acquisition_paths(acquisition_paths)

    def _failure(self, read_error: str) -> dict:
        return {
            "records": (),
            "missing_paths": (),
            "read_error": read_error,
            "commit_sha": self._commit_sha,
        }

    def __call__(self) -> dict:
        try:
            commit_read = demo1b_github_transport.read_commit(
                self._fetch, commit_sha=self._commit_sha
            )
            if commit_read.read_error is not None:
                return self._failure(commit_read.read_error)
            tree_sha = commit_read.value["commit"]["tree"]["sha"]  # type: ignore[index]

            tree_read = demo1b_github_transport.read_tree(self._fetch, tree_sha=tree_sha)
            if tree_read.read_error is not None:
                return self._failure(tree_read.read_error)
            entries_by_path = {
                entry.get("path"): entry
                for entry in tree_read.value.get("tree", [])  # type: ignore[union-attr]
                if isinstance(entry, dict)
            }

            records: list[dict] = []
            missing_paths: list[str] = []
            for path in sorted(self._acquisition_paths):
                entry = entries_by_path.get(path)
                if entry is None or entry.get("type") != "blob":
                    missing_paths.append(path)
                    continue
                blob_read = demo1b_github_transport.read_blob(self._fetch, blob_sha=entry["sha"])
                if blob_read.read_error is not None:
                    return self._failure(blob_read.read_error)
                records.append(
                    build_live_repository_evidence_record(
                        commit_sha=self._commit_sha,
                        path=path,
                        blob_bytes=blob_read.value,  # type: ignore[arg-type]
                        evidence_record_id=(
                            f"EV-{REPOSITORY_EVIDENCE_RECORD_ID_START + len(records):04d}"
                        ),
                        recorded_at_utc=blob_read.response.retrieved_at_utc,
                    )
                )
        except demo1b_github_transport.TransportRefusedError as exc:
            return self._failure(f"TransportRefused: {exc.code}")
        except Exception as exc:  # noqa: BLE001 -- last layer only, never the message (T-30-41)
            return self._failure(f"ProviderFailure: {type(exc).__name__}")

        return {
            "records": tuple(records),
            "missing_paths": tuple(missing_paths),
            "read_error": None,
            "commit_sha": self._commit_sha,
        }


# Each declared capability control paired with the test that gates it, checked by `ast` against
# the real top-level `def`s of `tests/test_demo1b_live_repository_evidence_provider.py`:
# `test_every_declared_capability_control_names_a_gate_that_exists`.
CAPABILITY_CONTROL_GATES: Final[tuple[tuple[str, str], ...]] = (
    (
        "LiveRepositoryEvidenceSource.__call__",
        "test_the_seam_call_signature_is_zero_argument",
    ),
    (
        "LiveRepositoryEvidencePreconditionError",
        "test_a_ref_name_or_short_sha_is_refused_at_construction",
    ),
    (
        "build_live_repository_evidence_record",
        "test_the_digest_is_recomputed_from_the_bytes_read",
    ),
)
