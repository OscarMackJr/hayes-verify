"""The single deliberately-impure Phase 4 module: the write capability, the sealed-record
validator, the deterministic serializer and digest, and the three injectable sources.

This is the only file in the Phase 4 surface permitted to call the file-open builtin -- enforced
by `tests/test_aa4_run_orchestration_purity.py::test_sink_module_is_the_only_writer_in_phase_four`
(plan 04-08). `src/hayes_verify/aa4_run_orchestration.py` must never import this module -- enforced
by `tests/test_aa4_run_orchestration_purity.py::test_orchestration_import_closure_is_allowlisted`.
Both checks discriminate on the same control fixture Phase 1 already committed
(`tests/fixtures/aa4_purity/violator_file_write.py`), which this module is the one deliberate,
sanctioned instance of.

**The import allowlist bounds the import, not the capability** -- the same defect class
`aa4_git_object_provider.py:16-21` names for Phase 2's verb allowlist, and
`aa4_fixture_evidence_provider.py:12-20` restates for Phase 3's imports. A module that accepts a
`Path` argument and calls a read or write method on it imports nothing from the forbidden-call set
and passes the purity assertion today while holding full filesystem capability (measured). That is
a fact about the gate's reach, recorded here and in this plan's threat register -- not a reason to
widen the shared allowlist mid-phase.

This module contains none of the ten network-capable modules the phase's own import sweep
enumerates -- enforced by
`tests/test_aa4_run_orchestration_purity.py::test_phase_four_network_capable_imports_are_confined`.
It reads and writes only under two directories it owns: the phase's committed run fixtures, and
the sink's own injected write root. It never reaches the frozen Wave 2D schema bundle (D3-16); its
schema directory is this repository's own top-level schema directory, not that bundle.

This module never deletes anything and never overwrites a record it has already sealed: it has no
recursive-removal call and no directory-teardown construct anywhere in it, and its one write path
uses exclusive creation, so a second seal under a `run_id` that already has a record on disk is
refused (`RECORD_ALREADY_SEALED`) rather than silently replacing the prior artifact (CR-04).
"""

from __future__ import annotations

# The filesystem-and-digest capability this module confines; see the module docstring above.
import hashlib
import json
from pathlib import Path
from typing import Final

from jsonschema import Draft202012Validator

REPOSITORY_ROOT: Final[Path] = Path(__file__).resolve().parents[2]

# D3-16: this is the repository's own top-level schema directory, never the frozen Wave 2D bundle
# a sibling module loads its two schemas from. Pointing this module at that bundle would put a
# forbidden schema one attribute access away from a validator this phase does need.
SCHEMA_DIR: Final[Path] = REPOSITORY_ROOT / "schemas"
SEALED_RECORD_SCHEMA_NAME: Final[str] = "aa4_sealed_run_record.schema.json"

# D4-02, measured: the alternative root this repository already tracks carries eighteen tracked
# files, including three modified Wave 2D paths REQUIREMENTS.md marks preserved-untouched -- a
# sink rooted there would sit one path-join bug away from protected user work. This root is
# gitignored, absent, and carries zero tracked files.
EVIDENCE_RUNS_DIR: Final[Path] = REPOSITORY_ROOT / "evidence" / "aa4_runs"

RUN_FIXTURE_DIR: Final[Path] = REPOSITORY_ROOT / "tests" / "fixtures" / "aa4_run_orchestration"


class RunPathOutsideEvidenceRootError(RuntimeError):
    """Raised -- never swallowed -- when a candidate write path resolves outside the sink's own
    injected root.

    Raising here is deliberate, mirroring `FixturePathOutsideEvidenceDirectoryError`
    (`aa4_fixture_evidence_provider.py:65-75`): a path escaping this module's own capability
    boundary is a programming error at that boundary, not a governance condition, so the
    never-raise rule does not apply to this private helper. The sink's outward-facing `__call__`
    contains this raise and returns a governed dict instead, so a refusal still surfaces as a
    governed stop rather than a crash (D4-04).
    """


class FixturePathOutsideRunFixtureDirectoryError(RuntimeError):
    """Raised -- never swallowed -- when an injected fixture path resolves outside
    `RUN_FIXTURE_DIR`.

    Raising here is deliberate for the same reason `RunPathOutsideEvidenceRootError` is: a path
    escaping this module's own fixture-directory boundary is a programming error at that boundary,
    not a governance condition. Applied at construction time, before any read is attempted.
    """


def _require_in_root(candidate: Path, root: Path, error: type[RuntimeError]) -> Path:
    """Resolve both `candidate` and `root`, and raise `error` unless the resolved candidate is the
    resolved root or the resolved root is among the candidate's parents.

    The structural twin of `aa4_fixture_evidence_provider._require_in_fixture_dir` and
    `aa4_evidence_contract._read_schema_bytes`'s own boundary guard, generalised over the error
    type so both the write root and the fixture root reuse the identical check.
    """
    resolved_root = root.resolve()
    resolved_candidate = candidate.resolve()
    if resolved_candidate != resolved_root and resolved_root not in resolved_candidate.parents:
        raise error(
            f"path resolved outside its required root: {candidate!r} -> {resolved_candidate} "
            f"(required root: {resolved_root})"
        )
    return resolved_candidate


def serialize_record(record: dict) -> str:
    """The **one** serializer: `json.dumps(record, indent=2, sort_keys=True)` plus a single
    trailing newline. The sink and the golden-fixture generation path (plan 04-06) both import
    this function so they cannot diverge on formatting while agreeing on content (D4-03).

    `sort_keys=True` is this repository's established determinism idiom
    (`pilots/github_collectors.py:66,78`).
    """
    return json.dumps(record, indent=2, sort_keys=True) + "\n"


def record_sha256(record: dict) -> str:
    """The hex digest of `serialize_record(record)`, encoded as UTF-8. Insertion-order independent
    because it is derived from the sorted-key serialization, never from the record's own dict
    iteration order."""
    return hashlib.sha256(serialize_record(record).encode("utf-8")).hexdigest()


_RUN_ID_FORBIDDEN_CHARACTERS: Final[str] = "/\\:"
_RUN_ID_FORBIDDEN_SEGMENT: Final[str] = ".."


def _run_id_is_malformed(run_id: object) -> bool:
    """`True` when `run_id` is not a non-empty string free of path separators, a drive marker, or
    a traversal segment. Checked before any path is built -- the schema half of this same defence
    is plan 04-02's `run_id` pattern; this is the runtime half (T-4-19)."""
    if not isinstance(run_id, str):
        return True
    if not run_id:
        return True
    if any(character in run_id for character in _RUN_ID_FORBIDDEN_CHARACTERS):
        return True
    return _RUN_ID_FORBIDDEN_SEGMENT in run_id


class RunRecordSink:
    """The phase's entire write capability. Confined to one file, reached only through injection
    (D4-01), rooted at an injected `root` -- `EVIDENCE_RUNS_DIR` is the shipped default a caller
    passes in, never a value this class reaches for on its own behalf. D4-16 depends on that
    distinction: the module constant exists to be read by the test suite, never written to by it.

    `__call__` never raises. A malformed or traversal-shaped `run_id` (including one containing a
    NUL byte, CR-05), a candidate path that escapes the injected root, a record that cannot be
    serialized (CR-05), a `run_id` that already has a sealed record on disk (`RECORD_ALREADY_
    SEALED`, CR-04), and a real OS-level write failure are each returned as a classified dict
    rather than propagated as an exception, so ORCH-01's verb has no ungoverned hole (D4-04).
    """

    def __init__(self, root: Path) -> None:
        self._root = Path(root).resolve()

    def __call__(self, record: dict) -> dict:
        run_id = record.get("run_id")
        if _run_id_is_malformed(run_id):
            return {
                "written": False,
                "relative_path": None,
                "record_sha256": None,
                "refusal": "RUN_ID_MALFORMED",
                # This module's own synthetic detail -- the offending value's type and length,
                # never the value itself (the CR-02(a) precedent).
                "refusal_detail": {
                    "value_type": type(run_id).__name__,
                    "value_length": len(run_id) if hasattr(run_id, "__len__") else None,
                },
            }

        candidate = self._root / f"{run_id}.json"
        try:
            resolved = _require_in_root(candidate, self._root, RunPathOutsideEvidenceRootError)
        except RunPathOutsideEvidenceRootError:
            return {
                "written": False,
                "relative_path": None,
                "record_sha256": None,
                "refusal": "PATH_OUTSIDE_ROOT",
                "refusal_detail": {},
            }
        except (ValueError, OSError) as exc:
            # CR-05(b): a run_id that is a well-formed str and free of the forbidden characters
            # `_run_id_is_malformed` checks for -- an embedded NUL byte is the measured case --
            # can still make `Path.resolve()` raise. That is a malformed run_id by the same
            # governance meaning as the checks above, not a path-containment escape and not an
            # OS-level write failure, so it is classified alongside them rather than left to
            # propagate.
            return {
                "written": False,
                "relative_path": None,
                "record_sha256": None,
                "refusal": "RUN_ID_MALFORMED",
                "refusal_detail": {"error_type": type(exc).__name__},
            }

        try:
            # CR-05(a): `json.dumps` raises `TypeError` for any non-JSON-serializable value
            # (a `set`, a `datetime`, a `Path`, ...) reachable anywhere inside `record` -- not an
            # `OSError`, so it must be contained here rather than by the write's own except
            # clause below.
            serialized = serialize_record(record)
            digest = record_sha256(record)
        except (TypeError, ValueError, RecursionError) as exc:
            return {
                "written": False,
                "relative_path": None,
                "record_sha256": None,
                "refusal": "RECORD_NOT_SERIALIZABLE",
                "refusal_detail": {"error_type": type(exc).__name__},
            }

        try:
            self._root.mkdir(parents=True, exist_ok=True)
            # "x" (exclusive creation) rather than "w": CR-04. The sealed-record schema describes
            # this as "the one permitted persistence in this milestone" -- a second seal under a
            # `run_id` that already has a record on disk must never silently truncate and replace
            # it. newline="\n" is still not cosmetic: without it, text mode translates "\n" to the
            # platform line ending, and the golden byte comparison (plan 04-06) would fail for a
            # reason that has nothing to do with the record.
            with open(resolved, "x", encoding="utf-8", newline="\n") as handle:
                handle.write(serialized)
        except FileExistsError:
            return {
                "written": False,
                "relative_path": None,
                "record_sha256": None,
                "refusal": "RECORD_ALREADY_SEALED",
                "refusal_detail": {},
            }
        except OSError as exc:
            return {
                "written": False,
                "relative_path": None,
                "record_sha256": None,
                "refusal": "WRITE_FAILED",
                "refusal_detail": {"error_type": type(exc).__name__},
            }

        return {
            "written": True,
            "relative_path": resolved.relative_to(self._root).as_posix(),
            "record_sha256": digest,
            "refusal": None,
            "refusal_detail": {},
        }


class SchemaPathOutsideSchemaDirectoryError(RuntimeError):
    """Raised -- never swallowed -- when the sealed-record schema name resolves outside
    `SCHEMA_DIR`.

    Raising here is deliberate for the same reason `RunPathOutsideEvidenceRootError` is: a path
    escaping this module's own capability boundary is a programming error at that boundary, not a
    governance condition. `SealedRecordValidator` contains any exception raised while loading the
    schema -- including this one -- and returns a governed `validator_available: False` verdict,
    so a refusal here still surfaces as a governed stop rather than a crash.
    """


def _load_sealed_record_schema() -> dict:
    """Read and parse the one committed sealed-run-record schema, fresh from disk on every call.

    Never cached, following the frozen-schema loader's own convention -- a cached schema is a
    schema that can silently be the wrong one.
    """
    candidate = SCHEMA_DIR / SEALED_RECORD_SCHEMA_NAME
    resolved = _require_in_root(candidate, SCHEMA_DIR, SchemaPathOutsideSchemaDirectoryError)
    raw = resolved.read_bytes()
    return json.loads(raw.decode("utf-8-sig"))


def sealed_record_errors(record: dict) -> list[str]:
    """Validation messages for `record` against the committed sealed-run-record schema.

    Returns `[]` for a valid record. This schema is self-contained with no cross-file reference,
    so no schema-resolution registry is needed here -- unlike the frozen contracts loader, which
    does need one for its own cross-file reference. The exception-raising validator form is
    reserved for callers explicitly opting into exceptions, never for this seam (D-05).
    """
    schema = _load_sealed_record_schema()
    validator = Draft202012Validator(schema)
    return sorted(error.message for error in validator.iter_errors(record))


class SealedRecordValidator:
    """The runtime consumer that makes the committed sealed-record schema load-bearing rather than
    inert (WR-04's root cause, closed here).

    `__call__` returns a three-key verdict rather than a boolean, because "the checker could not
    run" and "the record is wrong" are different findings -- collapsing them into one channel is
    the conflation caught in this repository's own prior review findings, restated here at this
    seam. `validator_available` is `False` only when the schema itself could not be loaded or
    compiled; it never carries record content, only the failing exception's type name.
    """

    def __call__(self, record: dict) -> dict:
        try:
            errors = sealed_record_errors(record)
        except Exception as exc:  # noqa: BLE001 -- classify, never propagate (D-05)
            return {
                "validator_available": False,
                "valid": False,
                "errors": [type(exc).__name__],
            }
        return {
            "validator_available": True,
            "valid": not errors,
            "errors": errors,
        }


class FixtureEnvelopeSource:
    """Zero-argument seam over one committed Phase 4 envelope-wrapper fixture, confined to
    `RUN_FIXTURE_DIR` at construction time. `path` is resolved and contained before any read is
    attempted; the call itself takes no argument -- everything the seam needs is bound in
    `__init__`, so a consuming module accepting only this Protocol never gains a `Path`-typed
    capability of its own.

    A parse failure or an absent `envelope` key returns `envelope_present: False` with a
    `parse_error` naming the condition, never the file's raw text (D-05).
    """

    def __init__(self, path: Path) -> None:
        self._path = _require_in_root(
            path, RUN_FIXTURE_DIR, FixturePathOutsideRunFixtureDirectoryError
        )

    def __call__(self) -> dict:
        try:
            raw = self._path.read_bytes()
            payload = json.loads(raw.decode("utf-8-sig"))
        except Exception as exc:  # noqa: BLE001 -- classify, never propagate (D-05)
            return {
                "envelope_present": False,
                "envelope": None,
                "parse_error": type(exc).__name__,
            }
        if not isinstance(payload, dict) or "envelope" not in payload:
            return {
                "envelope_present": False,
                "envelope": None,
                "parse_error": "ENVELOPE_KEY_MISSING",
            }
        return {
            "envelope_present": True,
            "envelope": payload["envelope"],
            "parse_error": None,
        }


class GovernedProvenanceSource:
    """Zero-argument seam returning exactly the five governed-result provenance keys
    (`schemas/aa4_governed_result.schema.json`'s provenance definition, `additionalProperties:
    false`). `repository_commit_sha` and `collected_at_utc` are bound at construction time; the
    call itself takes no argument."""

    def __init__(self, repository_commit_sha: str, collected_at_utc: str) -> None:
        self._repository_commit_sha = repository_commit_sha
        self._collected_at_utc = collected_at_utc

    def __call__(self) -> dict:
        return {
            "collector": "aa4_run_orchestration",
            "collector_version": "1.0.0",
            "repository_commit_sha": self._repository_commit_sha,
            "collected_at_utc": self._collected_at_utc,
            "command_or_method": "sealed_run_record",
        }


class FixedInstantClock:
    """Zero-argument seam returning a fixed instant rather than a clock read. D4-03 makes
    determinism a hard constraint on every field of the sealed record: a wall-clock read would
    break the golden byte comparison by construction. The correct response to that constraint is
    to make the value derived, never to weaken the comparison."""

    def __init__(self, instant: str) -> None:
        self._instant = instant

    def __call__(self) -> dict:
        return {"instant_utc": self._instant}
