"""ACQUIRE-02's platform-evidence provider seam: a `demo1a_`-namespace, transport-agnostic seam
serving exactly the approved profile's two `EMS_PLATFORM_EVIDENCE` controls (EMS-CTRL-022,
EMS-CTRL-042, D24-06) from authored, recorded fixture responses -- never a live call.

**Why this module exists rather than reusing the earlier AA4-namespace fixture-evidence provider
(D24-02).** Every Phase 23-27 sweep and ancestry predicate already recognises `demo1a_` paths, so a
`demo1a_` seam inherits those guards for free and does not widen SEC-23-01's exposure. That earlier
provider's 307 proven lines are read here as the reference shape only, and are never imported --
a scan of this file's own source for either the earlier provider's module name or its neighbouring
contract module's name finds nothing (D24-02's own acceptance check).

**The import allowlist bounds the import, not the capability** -- the same defect class
`aa4_git_object_provider.py:16-21` names for Phase 2's verb allowlist, restated here for imports
(the earlier fixture-evidence provider's own module docstring restates it again for this phase).
`assert_pure`'s import-closure check does not detect an injected `Path` read: a module that
accepts a `Path` argument and calls `.read_text()` on it imports nothing forbidden and passes an
import-closure check today while holding full filesystem capability (measured, "probe R1"). Every
seam this module exposes is a zero-argument callable returning already-read data, never one typed
`(path: Path)` -- the zero-argument contract, proven by
`test_every_platform_seam_call_signature_is_zero_argument`, is what makes the purity claim about
the consuming orchestrator *true*, not merely *green*.

**Two independent controls stand behind D24-03's "no network call is possible" claim, and neither
covers the other's channel.** One test proves no network-capable module is reachable through this
module's own imports -- it does not see an injected `Path`-typed seam (the zero-argument contract
above is what closes that gap) and it does not see a subprocess channel opened by a non-import
mechanism. A second test proves the acquisition path opens no in-process socket while
`tests/aa4_suite_netblock.py`'s block is installed -- it does not cover a subprocess channel, which
the import-closure proof covers by proving `subprocess` is not in this module's closure at all.
Neither test's docstring, nor this phase's threat model, claims that either proof alone establishes
"no network call is possible": the claim is joint, carried by the pair (T-24-41, T-24-42, T-24-55).

**Digest recomputation, never trust (ACQUIRE-03).** `build_platform_evidence_record` recomputes
`content_sha256` from the fixture's own `response` member; it never reads a fixture's
`declared_content_sha256` field, which exists for human inspection only.
`test_the_declared_digest_field_is_never_read` is the enforcing check.

**Fixture file list, never a hard-coded name list (D3-22).** `PlatformEvidenceSource.__call__`
derives its file list from `sorted(fixture_dir.glob(PLATFORM_FIXTURE_GLOB))`, so a fixture added or
renamed is picked up automatically -- the enforcing test derives the expected control-id set from
the approved profile rather than retyping it, so the fixture set and the profile cannot silently
drift apart.

**D24-06 bounds what this provider is for.** It serves exactly EMS-CTRL-022 and EMS-CTRL-042's
`EMS_PLATFORM_EVIDENCE` evidence; no plan in this phase widens acquisition to a third evidence
class.

Import allowlist: `__future__`, `hashlib`, `json`, `pathlib`, `typing`. No `os`, `subprocess`,
`shutil`, `importlib`, `socket`, `ssl`, `http`, `urllib`, or any third-party HTTP client.

Reproduction (never an unbound interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_platform_evidence_provider.py
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Final

REPOSITORY_ROOT: Final[Path] = Path(__file__).resolve().parents[2]
PLATFORM_FIXTURE_DIR: Final[Path] = (
    REPOSITORY_ROOT / "tests" / "fixtures" / "demo1a" / "platform"
)
PLATFORM_FIXTURE_GLOB: Final[str] = "platform_response_*.json"
FIXTURE_SOURCE_PREFIX: Final[str] = "fixture:"
PLATFORM_EVIDENCE_SOURCE_CLASS: Final[str] = "EMS_PLATFORM_EVIDENCE"
PLATFORM_ACQUISITION_METHOD: Final[str] = "FIXTURE_RECORDED_RESPONSE"
# The repository-evidence provider's own record ids start at 1 (EV-0001, EV-0002, ...); starting
# this provider's own ids at 1001 keeps the two ranges from colliding by construction, without
# either provider needing to know about the other's allocation.
PLATFORM_EVIDENCE_RECORD_ID_START: Final[int] = 1001


class PlatformFixturePathOutsideDirectoryError(RuntimeError):
    """Raised -- never swallowed -- when a fixture path resolves outside the bound fixture
    directory.

    Raising here is deliberate, mirroring the earlier fixture-evidence provider's own equivalently
    named error class: a path escaping this module's own capability boundary is a programming
    error at the boundary, not a governance condition. The consuming
    orchestrator converts any provider exception into a governed stop, so a refusal here still
    surfaces as a governed stop rather than an ungoverned crash.
    """


def _require_in_fixture_dir(path: Path, *, fixture_dir: Path) -> Path:
    """Resolve `path` and assert it lies inside `fixture_dir`, raising
    `PlatformFixturePathOutsideDirectoryError` otherwise.

    Unlike the reference module's `_require_in_fixture_dir`, the containing directory is a
    **parameter**, resolved at call time, rather than a module-level constant -- so a test can bind
    the seam to a `tmp_path` directory without this guard contradicting it.
    """
    resolved_dir = Path(fixture_dir).resolve()
    candidate = Path(path).resolve()
    if candidate != resolved_dir and resolved_dir not in candidate.parents:
        raise PlatformFixturePathOutsideDirectoryError(
            f"fixture path resolved outside the bound fixture directory: {path!r} -> {candidate}"
        )
    return candidate


def build_platform_evidence_record(
    *,
    fixture_path: Path,
    fixture_dir: Path,
    evidence_record_id: str,
    recorded_at_utc: str,
) -> dict:
    """Assemble one six-key evidence record (`$defs/evidence_record`) from a committed,
    authored recorded-response fixture under `fixture_dir`.

    The path is confined to `fixture_dir` before anything is read. The fixture's `response` member
    is canonicalised with `json.dumps(response, sort_keys=True)` and hashed with `hashlib.sha256`
    -- the same idiom the earlier fixture-evidence provider's own record builder uses. The
    fixture's own `declared_content_sha256` field is never read here -- it exists for human
    inspection only;
    `test_the_declared_digest_field_is_never_read` is the enforcing check for that non-read
    (ACQUIRE-03).
    """
    resolved = _require_in_fixture_dir(fixture_path, fixture_dir=fixture_dir)
    text = resolved.read_bytes().decode("utf-8")
    payload = json.loads(text)
    response = payload["response"]
    canonical = json.dumps(response, sort_keys=True)
    digest = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
    source = FIXTURE_SOURCE_PREFIX + resolved.relative_to(REPOSITORY_ROOT).as_posix()
    return {
        "evidence_record_id": evidence_record_id,
        "evidence_source_class": PLATFORM_EVIDENCE_SOURCE_CLASS,
        "source": source,
        "acquisition_method": PLATFORM_ACQUISITION_METHOD,
        "recorded_at_utc": recorded_at_utc,
        "content_sha256": digest,
    }


class PlatformEvidenceSource:
    """`__call__(self) -> dict` seam: assembles one evidence record per committed recorded-response
    fixture under `fixture_dir`, in sorted glob order.

    Every capability (the fixture directory, the record-id start, the recording timestamp) is bound
    at `__init__` time; `__call__` takes only `self` -- proven by
    `test_every_platform_seam_call_signature_is_zero_argument`. `fixture_dir` and
    `evidence_record_id_start` are resolved from the module globals **at call time** when the
    argument is `None`, never through a default argument (the W2 lesson: a default binds at `def`
    time and a test cannot rebind it).

    Never raises on a read or parse failure (D-05, the `_call_authorization_provider` rule):
    `__call__` returns `{"records": (), "read_error": "<type>: <message>"}` instead --
    `test_the_seam_classifies_a_read_failure_instead_of_raising` is the enforcing check.
    """

    def __init__(
        self,
        *,
        recorded_at_utc: str,
        fixture_dir: Path | None = None,
        evidence_record_id_start: int | None = None,
    ) -> None:
        self._recorded_at_utc = recorded_at_utc
        self._fixture_dir = fixture_dir if fixture_dir is not None else PLATFORM_FIXTURE_DIR
        self._evidence_record_id_start = (
            evidence_record_id_start
            if evidence_record_id_start is not None
            else PLATFORM_EVIDENCE_RECORD_ID_START
        )

    def __call__(self) -> dict:
        try:
            fixture_paths = sorted(self._fixture_dir.glob(PLATFORM_FIXTURE_GLOB))
            records = tuple(
                build_platform_evidence_record(
                    fixture_path=fixture_path,
                    fixture_dir=self._fixture_dir,
                    evidence_record_id=f"EV-{self._evidence_record_id_start + offset:04d}",
                    recorded_at_utc=self._recorded_at_utc,
                )
                for offset, fixture_path in enumerate(fixture_paths)
            )
        except Exception as exc:  # noqa: BLE001 -- classify, never propagate (D-05)
            return {"records": (), "read_error": f"{type(exc).__name__}: {exc}"}
        return {"records": records, "read_error": None}


# Each declared capability control paired with the test that gates it, checked by `ast` against
# the real top-level `def`s of `tests/test_demo1a_platform_evidence_provider.py`:
# `test_every_declared_capability_control_names_a_gate_that_exists`. The fourth control this
# module carries -- classifying rather than raising on a read failure (D-05) -- is proven by
# `test_the_seam_classifies_a_read_failure_instead_of_raising` and is deliberately not listed here:
# it is a correctness property of `__call__` as a whole, not a distinct capability boundary the
# three pairs below each own one function or class for.
CAPABILITY_CONTROL_GATES: Final[tuple[tuple[str, str], ...]] = (
    (
        "PlatformEvidenceSource.__call__",
        "test_every_platform_seam_call_signature_is_zero_argument",
    ),
    (
        "_require_in_fixture_dir",
        "test_a_fixture_path_outside_the_bound_directory_is_refused",
    ),
    (
        "build_platform_evidence_record",
        "test_the_declared_digest_field_is_never_read",
    ),
)
