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
from pathlib import Path
from typing import Final

from hayes_verify.aa4_evidence_contract import (
    CONTRACT_VERSION,
    CONTROL_ID_EMS_FORM,
    WAVE,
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
