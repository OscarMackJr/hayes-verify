"""ACQUIRE-01's repository-evidence provider seam: a `demo1a_`-namespace, commit-bound seam
serving exactly the approved profile's fifteen `EMS_REPOSITORY_EVIDENCE` controls (D24-06) by
reading a fixture repository's committed content **at the contracted SHA** -- never its working
tree.

Counterpart to plan 24-04's `demo1a_platform_evidence_provider.py`; both are impure capability
holders behind zero-argument seams, and the pure orchestrator that composes them (plan 24-07) never
imports either directly.

**The import allowlist bounds the import, not the capability** -- the same defect class
`aa4_git_object_provider.py:16-21` names for Phase 2's verb allowlist, restated here for imports,
and again by the platform seam's own docstring for this phase.
`assert_pure`'s import-closure check does not detect an injected `Path` read: a module that accepts
a `Path` argument and calls a filesystem method on it imports nothing forbidden and passes an
import-closure check today while holding full filesystem capability (measured, "probe R1"). Every
seam this module exposes is a zero-argument callable returning already-read data, never one typed
`(path: Path)` -- the zero-argument contract, proven by
`test_every_repository_seam_call_signature_is_zero_argument`, is what makes the purity claim about
the consuming orchestrator *true*, not merely *green*.

**Verb-allowlist position.** This module declares no `ALLOWED_GIT_VERBS` of its own. It operates
entirely under `hayes_verify.demo1a_git_reader.ALLOWED_GIT_VERBS`
(`REPOSITORY_VERB_ALLOWLIST_SOURCE`), reaching exactly `cat-file`
(`REPOSITORY_REACHED_GIT_VERBS`), through `walk_blobs` and `read_blob_bytes` alone. It reaches
none of `rev-parse`, `for-each-ref` or `merge-base`.

**ACQUIRE-01: every read is addressed by commit.** `RepositoryEvidenceSource.__call__` walks the
blob inventory of one contracted commit (`walk_blobs`) and reads each declared path's blob by its
own object id (`read_blob_bytes`) -- neither call ever consults the repository's working tree, so a
working-tree edit cannot change what a record reports.
`test_the_provider_reads_the_contracted_commit_and_not_the_working_tree` is the check that proves
this operationally, by making the two disagree and asserting the record still carries the
committed digest.

**The envelope reports the commit every read in it was addressed by (D24-10).** Proving the reads
are addressed by commit says nothing about *which* commit, and the seam is the only party that
knows: it is a zero-argument callable, so the pure orchestrator that composes it cannot pass a
commit in and cannot read a repository to find one out. `__call__` therefore returns `commit_sha`
alongside `records`, `missing_paths` and `read_error` -- the object name `walk_blobs` was handed and
every `read_blob_bytes` in that envelope descends from -- so a consumer can compare it with the
commit its target contract names. Without that member the binding stopped here: the orchestrator
had no way to tell evidence read at the contracted commit from evidence read at any other, and the
invariant survived only because every caller happened to wire the same SHA into both seams.
`test_the_repository_envelope_reports_the_commit_it_read` is the enforcing check, and
`test_the_envelope_reports_its_commit_on_the_read_failure_path` covers the classified-failure
envelope, where the member matters most: an envelope carrying no record at all is exactly where a
reader most needs to know which commit produced nothing.

**Digest recomputation, never trust (ACQUIRE-03).** `build_repository_evidence_record` recomputes
`content_sha256` as `hashlib.sha256(blob_bytes).hexdigest()` from the bytes it is handed; it never
reads a digest from any input field. `test_the_record_digest_is_recomputed_from_the_blob_bytes` is
the enforcing check, both directions.

**A declared evidence path absent at the contracted commit is reported, never dropped.** A path in
`acquisition_paths` that is not a key of the commit's own blob inventory is appended to
`missing_paths`; `read_error` stays `None`. Silently dropping such a path is how an acquisition gap
becomes an evaluation conclusion in a later phase --
`test_a_declared_path_absent_at_the_contracted_commit_is_reported_not_dropped` is the check that
forbids it.

**Three independent controls stand behind D24-03's "no network call is possible" claim for this
module's own closure, and none covers another's channel.** One test proves no network-capable
module is reachable through this module's own imports; it does not see the subprocess channel this
module *does* legitimately reach (`subprocess`, through `demo1a_git_reader` alone) -- that channel
is bounded instead by a second, separate control proving the only reachable subprocess reader is
the sanctioned four-verb one. A third test proves the acquisition path opens no in-process socket
while `tests/aa4_suite_netblock.py`'s block is installed. No docstring here, and no row of this
plan's threat model, claims that any one of the three establishes "no network call is possible" by
itself -- the claim is joint (T-24-74, T-24-75, T-24-76).

**D24-06 bounds what this provider is for.** It serves exactly the approved profile's fifteen
`EMS_REPOSITORY_EVIDENCE` controls; no plan in this phase widens acquisition to a third evidence
class.

Import allowlist: `__future__`, `hashlib`, `pathlib`, `typing`, plus `walk_blobs`,
`read_blob_bytes`, `GitReadError` and `MalformedObjectNameError` from
`hayes_verify.demo1a_git_reader`. No `os`, `json`, `shutil`, `importlib`, `socket`, `ssl`, `http`,
`urllib`, or any third-party HTTP client, imported directly by this module.

Reproduction (never an unbound interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_repository_evidence_provider.py
"""

from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Final

from hayes_verify.demo1a_git_reader import (
    GitReadError,
    MalformedObjectNameError,
    read_blob_bytes,
    walk_blobs,
)

REPOSITORY_EVIDENCE_SOURCE_CLASS: Final[str] = "EMS_REPOSITORY_EVIDENCE"
REPOSITORY_ACQUISITION_METHOD: Final[str] = "FIXTURE_GIT_BLOB_READ"
FIXTURE_SOURCE_PREFIX: Final[str] = "fixture:"
# The platform seam's own ids start at 1001 (see its own module docstring); starting this
# provider's own ids at 1 keeps the two ranges from colliding by construction, without either
# provider needing to know about the other's allocation.
REPOSITORY_EVIDENCE_RECORD_ID_START: Final[int] = 1
REPOSITORY_VERB_ALLOWLIST_SOURCE: Final[str] = "hayes_verify.demo1a_git_reader.ALLOWED_GIT_VERBS"
REPOSITORY_REACHED_GIT_VERBS: Final[frozenset[str]] = frozenset({"cat-file"})


class RepositoryEvidencePreconditionError(ValueError):
    """Raised -- never swallowed -- for a caller error that is not a governance condition: a
    `repository_root` that is not a `Path`, a `commit_sha` that is not a `str`, or
    `acquisition_paths` that is not a tuple or list.

    Raising here is deliberate, mirroring the platform seam's own confinement error: a malformed
    construction argument is a programming error at the boundary, not something a fixture
    repository's own content could cause, and not a condition a governed result should carry. The
    consuming orchestrator converts any provider exception into a governed stop, so a refusal here
    still surfaces as a governed stop rather than an ungoverned crash.
    `test_a_malformed_construction_argument_is_refused` is the enforcing check.
    """


def build_repository_evidence_record(
    *,
    repository_name: str,
    path: str,
    blob_bytes: bytes,
    evidence_record_id: str,
    recorded_at_utc: str,
) -> dict:
    """Assemble one six-key evidence record (`$defs/evidence_record`) from bytes already read.

    A pure builder: it takes the blob's bytes as a parameter rather than a path or a blob id, so it
    holds no read capability of its own -- the read stays in `RepositoryEvidenceSource.__call__`.
    `content_sha256` is `hashlib.sha256(blob_bytes).hexdigest()`, recomputed from exactly the bytes
    this record names and never read from any field of any input (ACQUIRE-03).
    """
    source = f"{FIXTURE_SOURCE_PREFIX}{repository_name}/{path}"
    digest = hashlib.sha256(blob_bytes).hexdigest()
    return {
        "evidence_record_id": evidence_record_id,
        "evidence_source_class": REPOSITORY_EVIDENCE_SOURCE_CLASS,
        "source": source,
        "acquisition_method": REPOSITORY_ACQUISITION_METHOD,
        "recorded_at_utc": recorded_at_utc,
        "content_sha256": digest,
    }


class RepositoryEvidenceSource:
    """`__call__(self) -> dict` seam: one evidence record per declared evidence path found in the
    contracted commit's blob inventory, in sorted path order.

    Every capability (the repository root, the contracted commit, the declared paths, the
    record-id start, the recording timestamp) is bound at `__init__` time; `__call__` takes only
    `self` -- proven by `test_every_repository_seam_call_signature_is_zero_argument`.
    `evidence_record_id_start` is resolved from the module global **at call time** when the bound
    value is `None`, never through a default argument (the W2 lesson: a default binds at `def` time
    and a test cannot rebind it) --
    `test_the_record_id_start_is_resolved_from_the_module_global_at_call_time` is the enforcing
    check.

    Never raises on a reader failure (D-05, the `_call_authorization_provider` rule):
    `__call__` returns
    `{"records": (), "missing_paths": (), "read_error": "<type>: <message>", "commit_sha": ...}`
    instead -- `test_the_seam_classifies_a_reader_failure_instead_of_raising` is the enforcing
    check.

    Every envelope, acquired or failed, names the commit its reads were addressed by under
    `commit_sha`, for the reason the module docstring states.
    """

    def __init__(
        self,
        *,
        repository_root: Path,
        commit_sha: str,
        repository_name: str,
        acquisition_paths: tuple[str, ...],
        recorded_at_utc: str,
        evidence_record_id_start: int | None = None,
    ) -> None:
        if not isinstance(repository_root, Path):
            raise RepositoryEvidencePreconditionError(
                f"repository_root must be a Path, got {type(repository_root).__name__}"
            )
        if not isinstance(commit_sha, str):
            raise RepositoryEvidencePreconditionError(
                f"commit_sha must be a str, got {type(commit_sha).__name__}"
            )
        if not isinstance(acquisition_paths, (tuple, list)):
            raise RepositoryEvidencePreconditionError(
                "acquisition_paths must be a tuple or list of str, got "
                f"{type(acquisition_paths).__name__}"
            )
        self._repository_root = repository_root
        self._commit_sha = commit_sha
        self._repository_name = repository_name
        self._acquisition_paths = tuple(acquisition_paths)
        self._recorded_at_utc = recorded_at_utc
        self._evidence_record_id_start = evidence_record_id_start

    def __call__(self) -> dict:
        start = (
            self._evidence_record_id_start
            if self._evidence_record_id_start is not None
            else REPOSITORY_EVIDENCE_RECORD_ID_START
        )
        try:
            inventory = walk_blobs(self._commit_sha, repository_root=self._repository_root)
            records: list[dict] = []
            missing_paths: list[str] = []
            for path in sorted(self._acquisition_paths):
                if path not in inventory:
                    missing_paths.append(path)
                    continue
                _mode, blob_sha = inventory[path]
                blob_bytes = read_blob_bytes(blob_sha, repository_root=self._repository_root)
                record = build_repository_evidence_record(
                    repository_name=self._repository_name,
                    path=path,
                    blob_bytes=blob_bytes,
                    evidence_record_id=f"EV-{start + len(records):04d}",
                    recorded_at_utc=self._recorded_at_utc,
                )
                records.append(record)
        except (GitReadError, MalformedObjectNameError) as exc:
            return {
                "records": (),
                "missing_paths": (),
                "read_error": f"{type(exc).__name__}: {exc}",
                "commit_sha": self._commit_sha,
            }
        return {
            "records": tuple(records),
            "missing_paths": tuple(missing_paths),
            "read_error": None,
            "commit_sha": self._commit_sha,
        }


# Each declared capability control paired with the test that gates it, checked by `ast` against
# the real top-level `def`s of `tests/test_demo1a_repository_evidence_provider.py`:
# `test_every_declared_capability_control_names_a_gate_that_exists`. Classifying rather than
# raising on a reader failure (D-05) is deliberately not a fifth entry here: it is a correctness
# property of `__call__` as a whole, not a distinct capability boundary one function or class owns
# -- the same carve-out `demo1a_platform_evidence_provider.CAPABILITY_CONTROL_GATES` states for its
# own read-failure classification. `RepositoryEvidencePreconditionError` is likewise not an entry:
# it is a construction-time precondition, gated by
# `test_a_malformed_construction_argument_is_refused`, not a capability this seam holds.
CAPABILITY_CONTROL_GATES: Final[tuple[tuple[str, str], ...]] = (
    (
        "RepositoryEvidenceSource.__call__",
        "test_every_repository_seam_call_signature_is_zero_argument",
    ),
    (
        "build_repository_evidence_record",
        "test_the_record_digest_is_recomputed_from_the_blob_bytes",
    ),
    (
        "REPOSITORY_REACHED_GIT_VERBS",
        "test_the_provider_reaches_only_the_declared_verb",
    ),
    (
        "REPOSITORY_EVIDENCE_RECORD_ID_START",
        "test_the_record_id_start_is_resolved_from_the_module_global_at_call_time",
    ),
)
