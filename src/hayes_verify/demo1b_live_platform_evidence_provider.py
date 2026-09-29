"""TRANSPORT-02's live platform-evidence seam: EMS-CTRL-022 from the repository metadata
endpoint (D30-03, Metadata: read) and EMS-CTRL-042 from the `.github/workflows/*.yml|*.yaml`
blobs read along commit -> tree -> blob (D30-04, Contents: read).

Fits `hayes_verify.demo1a_evidence_acquisition.PlatformEvidenceProvider`'s envelope exactly --
two keys only, `{"records", "read_error"}` -- mirroring `demo1a_platform_evidence_provider.py`'s
never-raise `__call__` shape, but sourcing from the live transport instead of authored fixtures.
`PLATFORM_EVIDENCE_SOURCE_CLASS` is set by this module's own record builder, never inferred from
which transport call produced the bytes (Pitfall 4, T-30-39): CTRL-042's workflow-blob reads
share the same commit -> tree -> blob mechanism the repository provider uses, but the class this
module stamps on every record it builds is always `EMS_PLATFORM_EVIDENCE`.

Per Pitfall 2 (30-RESEARCH.md): every HTTP and body condition is classified by
`demo1b_github_transport`'s typed reads into a named `read_error` string before the last-layer
catch below is ever reached.

An absent `security_and_analysis` block on the repository-metadata response still yields the
EV-1001 record (D30-03 disclosure): the control may resolve UNSUPPORTED downstream, but the
record itself is not refused for it (T-30-44, accepted).

Import allowlist: `__future__`, `hashlib`, `json`, `typing`, and `from hayes_verify import
demo1b_github_transport`, reading only `REPOSITORY_OWNER`, `REPOSITORY_NAME`, `read_repository`,
`read_commit`, `read_tree`, `read_blob`, `TransportRefusedError`, `Fetch`. No `os`, `re`,
`socket`, `http`, `urllib`, or any other `hayes_verify` module.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1b_live_platform_evidence_provider.py
"""

from __future__ import annotations

import hashlib
import json
from typing import Final

from hayes_verify import demo1b_github_transport

LIVE_SOURCE_PREFIX: Final[str] = "live_github_api:"
PLATFORM_EVIDENCE_SOURCE_CLASS: Final[str] = "EMS_PLATFORM_EVIDENCE"
REPOSITORY_METADATA_ACQUISITION_METHOD: Final[str] = "LIVE_GITHUB_REPOSITORY_METADATA_READ"
WORKFLOW_ACQUISITION_METHOD: Final[str] = "LIVE_GITHUB_WORKFLOW_BLOB_READ"
WORKFLOW_DIRECTORY: Final[str] = ".github/workflows/"
WORKFLOW_SUFFIXES: Final[tuple[str, ...]] = (".yml", ".yaml")
PLATFORM_EVIDENCE_RECORD_ID_START: Final[int] = 1001


class LivePlatformEvidencePreconditionError(ValueError):
    """Raised -- never swallowed -- at construction for a `commit_sha` not fullmatching
    `[0-9a-f]{40}` (never a ref or a short sha). A programming error at the boundary, not a
    governance condition; the consuming orchestrator converts any provider exception into a
    governed stop.
    """


def _validate_commit_sha(commit_sha: object) -> str:
    if not isinstance(commit_sha, str) or len(commit_sha) != 40:
        raise LivePlatformEvidencePreconditionError(
            f"commit_sha must be a full 40-hex lowercase sha, never a ref: {commit_sha!r}"
        )
    if any(character not in "0123456789abcdef" for character in commit_sha):
        raise LivePlatformEvidencePreconditionError(
            f"commit_sha must be a full 40-hex lowercase sha, never a ref: {commit_sha!r}"
        )
    return commit_sha


def _is_workflow_blob_path(path: object) -> bool:
    """`True` for a blob path directly under `WORKFLOW_DIRECTORY` (no further `/`) whose name
    ends in one of `WORKFLOW_SUFFIXES`."""
    if not isinstance(path, str) or not path.startswith(WORKFLOW_DIRECTORY):
        return False
    tail = path[len(WORKFLOW_DIRECTORY) :]
    if not tail or "/" in tail:
        return False
    return tail.endswith(WORKFLOW_SUFFIXES)


def _build_repository_metadata_record(
    *, document: dict, evidence_record_id: str, recorded_at_utc: str
) -> dict:
    canonical = json.dumps(document, sort_keys=True)
    digest = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
    source = (
        f"{LIVE_SOURCE_PREFIX}{demo1b_github_transport.REPOSITORY_OWNER}/"
        f"{demo1b_github_transport.REPOSITORY_NAME}:repository_metadata"
    )
    return {
        "evidence_record_id": evidence_record_id,
        "evidence_source_class": PLATFORM_EVIDENCE_SOURCE_CLASS,
        "source": source,
        "acquisition_method": REPOSITORY_METADATA_ACQUISITION_METHOD,
        "recorded_at_utc": recorded_at_utc,
        "content_sha256": digest,
    }


def _build_workflow_blob_record(
    *, commit_sha: str, path: str, blob_bytes: bytes, evidence_record_id: str, recorded_at_utc: str
) -> dict:
    digest = hashlib.sha256(blob_bytes).hexdigest()
    source = (
        f"{LIVE_SOURCE_PREFIX}{demo1b_github_transport.REPOSITORY_OWNER}/"
        f"{demo1b_github_transport.REPOSITORY_NAME}@{commit_sha}:{path}"
    )
    return {
        "evidence_record_id": evidence_record_id,
        "evidence_source_class": PLATFORM_EVIDENCE_SOURCE_CLASS,
        "source": source,
        "acquisition_method": WORKFLOW_ACQUISITION_METHOD,
        "recorded_at_utc": recorded_at_utc,
        "content_sha256": digest,
    }


class LivePlatformEvidenceSource:
    """`__call__(self) -> dict` seam: EMS-CTRL-022's record from the repository metadata
    endpoint, then EMS-CTRL-042's records from the workflow blobs at one pinned commit.

    Every capability (the injected `fetch`, the pinned `commit_sha`) is bound at `__init__`
    time; `__call__` takes only `self` -- `test_the_seam_call_signature_is_zero_argument` is the
    enforcing check.

    Never raises: `__call__` returns `{"records": (), "read_error": "<cause>"}` on any
    classified failure -- `test_the_seam_never_raises_for_any_classified_failure` is the
    enforcing check.
    """

    def __init__(self, *, fetch: demo1b_github_transport.Fetch, commit_sha: str) -> None:
        self._fetch = fetch
        self._commit_sha = _validate_commit_sha(commit_sha)

    def __call__(self) -> dict:
        try:
            repository_read = demo1b_github_transport.read_repository(self._fetch)
            if repository_read.read_error is not None:
                return {"records": (), "read_error": repository_read.read_error}

            records: list[dict] = [
                _build_repository_metadata_record(
                    document=repository_read.value,  # type: ignore[arg-type]
                    evidence_record_id=f"EV-{PLATFORM_EVIDENCE_RECORD_ID_START:04d}",
                    recorded_at_utc=repository_read.response.retrieved_at_utc,
                )
            ]

            commit_read = demo1b_github_transport.read_commit(
                self._fetch, commit_sha=self._commit_sha
            )
            if commit_read.read_error is not None:
                return {"records": (), "read_error": commit_read.read_error}
            tree_sha = commit_read.value["commit"]["tree"]["sha"]  # type: ignore[index]

            tree_read = demo1b_github_transport.read_tree(self._fetch, tree_sha=tree_sha)
            if tree_read.read_error is not None:
                return {"records": (), "read_error": tree_read.read_error}

            workflow_paths = sorted(
                entry.get("path")
                for entry in tree_read.value.get("tree", [])  # type: ignore[union-attr]
                if isinstance(entry, dict)
                and entry.get("type") == "blob"
                and _is_workflow_blob_path(entry.get("path"))
            )
            entries_by_path = {
                entry.get("path"): entry
                for entry in tree_read.value.get("tree", [])  # type: ignore[union-attr]
                if isinstance(entry, dict)
            }
            for path in workflow_paths:
                entry = entries_by_path[path]
                blob_read = demo1b_github_transport.read_blob(self._fetch, blob_sha=entry["sha"])
                if blob_read.read_error is not None:
                    return {"records": (), "read_error": blob_read.read_error}
                records.append(
                    _build_workflow_blob_record(
                        commit_sha=self._commit_sha,
                        path=path,
                        blob_bytes=blob_read.value,  # type: ignore[arg-type]
                        evidence_record_id=(
                            f"EV-{PLATFORM_EVIDENCE_RECORD_ID_START + len(records):04d}"
                        ),
                        recorded_at_utc=blob_read.response.retrieved_at_utc,
                    )
                )
        except demo1b_github_transport.TransportRefusedError as exc:
            return {"records": (), "read_error": f"TransportRefused: {exc.code}"}
        except Exception as exc:  # noqa: BLE001 -- last layer only, never the message (T-30-41)
            return {"records": (), "read_error": f"ProviderFailure: {type(exc).__name__}"}

        return {"records": tuple(records), "read_error": None}


# Each declared capability control paired with the test that gates it, checked by `ast` against
# the real top-level `def`s of `tests/test_demo1b_live_platform_evidence_provider.py`:
# `test_every_declared_capability_control_names_a_gate_that_exists`.
CAPABILITY_CONTROL_GATES: Final[tuple[tuple[str, str], ...]] = (
    (
        "LivePlatformEvidenceSource.__call__",
        "test_the_seam_call_signature_is_zero_argument",
    ),
    (
        "LivePlatformEvidencePreconditionError",
        "test_a_ref_name_or_short_sha_is_refused_at_construction",
    ),
    (
        "PLATFORM_EVIDENCE_SOURCE_CLASS",
        "test_ctrl_042_evidence_source_class_is_platform_not_repository",
    ),
    (
        "_is_workflow_blob_path",
        "test_only_workflow_yaml_files_directly_under_the_workflows_directory_are_read",
    ),
)
