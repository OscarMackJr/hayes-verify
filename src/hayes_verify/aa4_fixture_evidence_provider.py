"""The single deliberately-impure Phase 3 module: fixture reading, the clock, and the two
provenance shapes -- the filesystem-and-clock capability holder for this phase's evidence
acquisition surface.

`src/hayes_verify/aa4_real_evidence.py` (plan 03-05) must never import this module. It reaches
every capability this module holds -- fixture evidence, committed authorization, the clock, and
governed-result provenance -- only through the four zero-argument Protocol seams defined below,
never through a direct import of this file. `test_real_evidence_import_closure_is_allowlisted`
and `test_real_evidence_does_not_import_its_providers` (plan 03-05/03-06) are the enforcing checks
for that non-import.

**The import allowlist bounds the import, not the capability** -- the same defect class
`aa4_git_object_provider.py:16-21` names for Phase 2's verb allowlist, restated here for imports.
`assert_pure`'s import-closure check does not detect an injected `Path` read: a module that
accepts a `Path` argument and calls `.read_text()` on it imports nothing in `FORBIDDEN_CALLS` and
passes `assert_pure` today while holding full filesystem capability (measured, probe R1). That is
why every seam this module exposes is a zero-argument callable returning already-read data, never
one typed `(path: Path)` -- the zero-argument contract is what makes the purity claim about
`aa4_real_evidence.py` *true*, not merely *green*. No threat row in this phase may claim more than
that narrower statement.

This module holds three distinct capabilities Phase 3 needs, all forbidden to the pure module by
`assert_pure`'s allowlist: `pathlib` (rejected, probe R2), `datetime` (rejected, probe R4), and
`jsonschema`/`referencing` (outside `ALLOWED_IMPORTS`, reached indirectly through
`aa4_evidence_contract.evidence_record_errors`). Fixture reading is confined to
`tests/fixtures/aa4_evidence/` and one named committed artifact, both behind a resolve-and-contain
check (`_require_in_fixture_dir`), mirroring `aa4_evidence_contract._read_schema_bytes`'s own
boundary guard.

This phase's impure modules need no network-capable import at all -- strictly stronger than
Phase 2's sweep could claim. Plan 03-07's Gate F-2 takes that stronger claim across the whole
derived phase surface; this file earns it by containing none of `subprocess`, `socket`, `http`,
`urllib`, `requests`, `httpx`, `ftplib`, `telnetlib`, `smtplib`, or `asyncio`.
"""

from __future__ import annotations

import hashlib
import json
from collections.abc import Callable
from datetime import UTC, datetime
from pathlib import Path
from typing import Final

from hayes_verify.aa4_evidence_contract import (
    CONTRACT_VERSION,
    CONTROL_ID_EMS_FORM,
    WAVE,
    evidence_record_errors,
)

REPOSITORY_ROOT: Final[Path] = Path(__file__).resolve().parents[2]
EVIDENCE_FIXTURE_DIR: Final[Path] = REPOSITORY_ROOT / "tests" / "fixtures" / "aa4_evidence"
COMMITTED_AUTHORIZATION_PATH: Final[Path] = (
    REPOSITORY_ROOT / "schemas" / "aa4_one_run_authorization.json"
)
FIXTURE_SOURCE_PREFIX: Final[str] = "fixture:"
COLLECTOR_NAME: Final[str] = "aa4_fixture_evidence_provider"
COLLECTOR_VERSION: Final[str] = "1.0.0"
COMMAND_OR_METHOD: Final[str] = "committed fixture inspection"
TARGET_IDENTITY: Final[str] = "REPO-001"
EVIDENCE_FIXTURE_GLOB: Final[str] = "evidence_*.json"


class FixturePathOutsideEvidenceDirectoryError(RuntimeError):
    """Raised -- never swallowed -- when a fixture or authorization path resolves outside
    `EVIDENCE_FIXTURE_DIR`.

    Raising here is deliberate, mirroring `UnsupportedGitVerbError`
    (`src/hayes_verify/aa4_git_object_provider.py:118-126`): a path escaping this module's own
    fixture-directory boundary is a programming error at the capability boundary, not a governance
    condition, so D-05's never-raise rule does not apply to it. The consuming seam in the pure
    module converts any provider exception into a governed tier-1 stop, so a refusal here still
    surfaces as a governed stop rather than an ungoverned crash.
    """


def _require_in_fixture_dir(path: Path) -> Path:
    """Resolve `path` and assert it lies inside `EVIDENCE_FIXTURE_DIR`, raising
    `FixturePathOutsideEvidenceDirectoryError` otherwise. Applied at construction time for every
    seam that binds a fixture path, and before every fixture read in `build_fixture_evidence_record`
    (T-3-25)."""
    resolved_dir = EVIDENCE_FIXTURE_DIR.resolve()
    candidate = Path(path).resolve()
    if candidate != resolved_dir and resolved_dir not in candidate.parents:
        raise FixturePathOutsideEvidenceDirectoryError(
            f"fixture path resolved outside the evidence fixture directory: "
            f"{path!r} -> {candidate}"
        )
    return candidate


def _repository_relative(path: Path) -> str:
    """The resolved `path` relative to `REPOSITORY_ROOT`, as a POSIX string."""
    return Path(path).resolve().relative_to(REPOSITORY_ROOT).as_posix()


def build_contracts_provenance(*, collected_at_utc: str, repository_commit_sha: str) -> dict:
    """The seven-key contracts provenance shape (`wave2d_provenance_envelope.schema.json`),
    stamped on every evidence record. `repository_commit_sha` arrives as an argument -- this
    module must not shell to git for it, since `subprocess` is forbidden here."""
    return {
        "collector": COLLECTOR_NAME,
        "collector_version": COLLECTOR_VERSION,
        "repository_path_or_url": str(REPOSITORY_ROOT),
        "repository_commit_sha": repository_commit_sha,
        "collected_at_utc": collected_at_utc,
        "command_or_method": COMMAND_OR_METHOD,
        "tool_versions": {},
    }


def build_governed_provenance(*, collected_at_utc: str, repository_commit_sha: str) -> dict:
    """The five-key governed-result provenance shape (`schemas/aa4_governed_result.schema.json`
    `$defs/provenance`), stamped on the single returned envelope.

    D3-11, measured in both directions: `repository_path_or_url` is *required* by the contracts
    provenance envelope and *forbidden* here. A shared provenance object fails one of the two
    validators, guaranteed -- so this builder omits the key entirely rather than setting it to
    `None`, and `build_contracts_provenance` above is a separate builder, never a shared one.
    """
    return {
        "collector": COLLECTOR_NAME,
        "collector_version": COLLECTOR_VERSION,
        "repository_commit_sha": repository_commit_sha,
        "collected_at_utc": collected_at_utc,
        "command_or_method": COMMAND_OR_METHOD,
    }


def build_fixture_evidence_record(
    *,
    fixture_path: Path,
    request_id: str,
    collected_at_utc: str,
    repository_commit_sha: str,
) -> dict:
    """Assemble one thirteen-key, contracts-shaped evidence record from a committed observation
    fixture under `EVIDENCE_FIXTURE_DIR`. The digest and canonicalisation follow
    `pilots/github_collectors.py:66,78`'s probe-verified idiom (copied as shape only, D3-21):
    `sha256(json.dumps(observation, sort_keys=True))`, and the same canonical string is the
    record's own `observation` field, so the digest is reproducible from the record alone.
    """
    resolved = _require_in_fixture_dir(fixture_path)
    payload = json.loads(resolved.read_bytes().decode("utf-8-sig"))
    evidence_type = payload["evidence_type"]
    observation = payload["observation"]
    canonical = json.dumps(observation, sort_keys=True)
    digest = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
    source = FIXTURE_SOURCE_PREFIX + _repository_relative(resolved)
    evidence_id = f"{request_id}-{resolved.stem}"
    return {
        "contract_version": CONTRACT_VERSION,
        "wave": WAVE,
        "evidence_id": evidence_id,
        "request_id": request_id,
        "control_id": CONTROL_ID_EMS_FORM,
        "target_id": TARGET_IDENTITY,
        "evidence_type": evidence_type,
        "source": source,
        "collected_at_utc": collected_at_utc,
        "sha256": digest,
        "observation": canonical,
        "provenance": build_contracts_provenance(
            collected_at_utc=collected_at_utc,
            repository_commit_sha=repository_commit_sha,
        ),
        "sensitive": False,
    }


_CANONICAL_UTC_SUFFIX: Final[str] = "+00:00"
_ZULU_UTC_SUFFIX: Final[str] = "Z"
_CANONICAL_UTC_LENGTH: Final[int] = 25
_ZULU_UTC_LENGTH: Final[int] = 20


def normalize_utc_instant(value: object) -> str | None:
    """Normalize a UTC instant to the canonical 25-character `YYYY-MM-DDTHH:MM:SS+00:00` form.

    Accepts exactly the two live forms in this repository: the `+00:00` form this codebase emits
    (`provenance.py:24`, `tests/test_aa4_governed_result_schema.py:22`) and the `Z` form the
    committed authorization record and `handoff.md:23` use verbatim. Anything else -- malformed,
    empty, whitespace-only, or truncated -- returns `None` rather than a plausible-looking
    fallback (D-11: a malformed value must not read as a valid one).

    This function exists because `'Z'` (0x5A) sorts above `'+'` (0x2B), so a naive lexicographic
    comparison of the two live forms is wrong for identical instants (D3-09). Normalizing both to
    one canonical string before anything compares them makes that comparison unnecessary.
    """
    if not isinstance(value, str):
        return None
    if len(value) == _CANONICAL_UTC_LENGTH and value.endswith(_CANONICAL_UTC_SUFFIX):
        candidate = value
    elif len(value) == _ZULU_UTC_LENGTH and value.endswith(_ZULU_UTC_SUFFIX):
        candidate = value[: -len(_ZULU_UTC_SUFFIX)] + _CANONICAL_UTC_SUFFIX
    else:
        return None
    try:
        datetime.strptime(candidate, "%Y-%m-%dT%H:%M:%S%z")
    except ValueError:
        return None
    return candidate


# The zero-argument contract below is what makes plan 03-05's purity claim true rather than
# merely passing (D3-18, T-3-19): `test_every_seam_call_signature_is_zero_argument` asserts every
# `__call__` here takes only `self`, with an inline control class whose `__call__` takes a `path`
# and must be reported as an offender. No seam here accepts a `Path` or any other argument --
# everything a seam needs is bound in `__init__`, following
# `aa4_git_object_provider.GitObjectSnapshotProvider.__init__` (`:214-230`).


def _read_authorization_contract(artifact_path: Path) -> dict:
    """Shared `AuthorizationProvider` implementation both authorization seams return.

    A missing file and a present-but-unparsable file are distinguishable by key combination,
    never by exception (D-11): absence yields `authorization_present` `False` with `parse_error`
    `None`; a malformed JSON body yields `authorization_present` `True` with `authorization`
    `None` and `parse_error` set to the exception's type name -- classified, never propagated,
    following `aa4_git_object_provider.py:254-261`.
    """
    relative = _repository_relative(artifact_path)
    if not artifact_path.exists():
        return {
            "artifact_path": relative,
            "authorization_present": False,
            "authorization": None,
            "parse_error": None,
        }
    try:
        payload = json.loads(artifact_path.read_bytes().decode("utf-8-sig"))
    except Exception as exc:  # noqa: BLE001 -- classify, never propagate (D-05)
        return {
            "artifact_path": relative,
            "authorization_present": True,
            "authorization": None,
            "parse_error": type(exc).__name__,
        }
    return {
        "artifact_path": relative,
        "authorization_present": True,
        "authorization": payload,
        "parse_error": None,
    }


class UtcClock:
    """`ClockProvider` seam: the current instant, normalized to the canonical 25-character
    `+00:00` form with sub-second precision truncated. `now_factory` is bound at construction
    time for testability -- the `__call__` itself takes no argument."""

    def __init__(self, now_factory: Callable[[], datetime] | None = None) -> None:
        self._now_factory = now_factory or (lambda: datetime.now(UTC))

    def __call__(self) -> str:
        instant = self._now_factory().astimezone(UTC).replace(microsecond=0)
        return instant.strftime("%Y-%m-%dT%H:%M:%S") + _CANONICAL_UTC_SUFFIX


class CommittedAuthorizationSource:
    """`AuthorizationProvider` seam over the committed `AA4-BLUTO-ONE-RUN-002` record of record
    (D3-05). `artifact_path` is bound at construction time; the call itself takes no argument."""

    def __init__(self, artifact_path: Path = COMMITTED_AUTHORIZATION_PATH) -> None:
        self._artifact_path = artifact_path

    def __call__(self) -> dict:
        return _read_authorization_contract(self._artifact_path)


class FixtureAuthorizationSource:
    """`AuthorizationProvider` seam over an injected fixture path confined to
    `EVIDENCE_FIXTURE_DIR` at construction time (D3-05, T-3-25). This is what tests inject to
    reach the record-producing path without touching the committed record."""

    def __init__(self, fixture_path: Path) -> None:
        self._fixture_path = _require_in_fixture_dir(fixture_path)

    def __call__(self) -> dict:
        return _read_authorization_contract(self._fixture_path)


class FixtureEvidenceSource:
    """`FixtureEvidenceProvider` seam: assembles one contracts-shaped evidence record per
    committed observation fixture. The file list is derived by globbing `fixture_dir` for
    `EVIDENCE_FIXTURE_GLOB` in sorted order -- never a hard-coded filename list (D3-22, T-2-43
    avoidance). Every returned record is run through `evidence_record_errors`; a non-empty error
    list is recorded in `record_validation_errors` keyed by `evidence_id` without dropping the
    record (D-07). A read or parse failure classifies `read_error` and leaves `records` empty --
    this seam must never raise on a governance-relevant condition (D-05)."""

    def __init__(
        self,
        *,
        request_id: str,
        collected_at_utc: str,
        repository_commit_sha: str,
        fixture_dir: Path = EVIDENCE_FIXTURE_DIR,
    ) -> None:
        self._request_id = request_id
        self._collected_at_utc = collected_at_utc
        self._repository_commit_sha = repository_commit_sha
        self._fixture_dir = fixture_dir

    def __call__(self) -> dict:
        relative_dir = _repository_relative(self._fixture_dir)
        try:
            fixture_paths = sorted(self._fixture_dir.glob(EVIDENCE_FIXTURE_GLOB))
        except OSError as exc:
            return {
                "fixture_directory": relative_dir,
                "records": [],
                "record_validation_errors": [],
                "read_error": type(exc).__name__,
            }

        records: list[dict] = []
        record_validation_errors: list[dict] = []
        read_error: str | None = None
        for fixture_path in fixture_paths:
            try:
                record = build_fixture_evidence_record(
                    fixture_path=fixture_path,
                    request_id=self._request_id,
                    collected_at_utc=self._collected_at_utc,
                    repository_commit_sha=self._repository_commit_sha,
                )
            except Exception as exc:  # noqa: BLE001 -- classify, never propagate (D-05)
                read_error = type(exc).__name__
                records = []
                record_validation_errors = []
                break
            errors = evidence_record_errors(record)
            records.append(record)
            if errors:
                record_validation_errors.append(
                    {"evidence_id": record["evidence_id"], "errors": errors}
                )

        return {
            "fixture_directory": relative_dir,
            "records": records,
            "record_validation_errors": record_validation_errors,
            "read_error": read_error,
        }


class GovernedProvenanceSource:
    """`GovernedProvenanceProvider` seam: the five-key governed-result provenance
    (`build_governed_provenance`), stamped on the single returned envelope. `collected_at_utc` and
    `repository_commit_sha` are bound at construction time; the call itself takes no argument."""

    def __init__(self, *, collected_at_utc: str, repository_commit_sha: str) -> None:
        self._collected_at_utc = collected_at_utc
        self._repository_commit_sha = repository_commit_sha

    def __call__(self) -> dict:
        return build_governed_provenance(
            collected_at_utc=self._collected_at_utc,
            repository_commit_sha=self._repository_commit_sha,
        )
