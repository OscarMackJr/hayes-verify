"""The evidence-record validator: a loader over the frozen contracts schemas, not a parallel one.

This module exists because D3-13 reversed the original Phase 3 plan to add `validate_evidence()`
to `ContractBundle` (`src/hayes_verify/contracts.py`). Two measurements taken in the phase's
update pass forced the reversal:

    1. `contracts.py` has **eight importers**, several of them serving the Wave 2D workstream
       `REQUIREMENTS.md` marks "must be preserved untouched" (`cli.py`, four tests, three scripts).
       Editing that class widens the blast radius of a change this phase does not need to make.
    2. `ContractBundle` already carries a sibling validator method that loads the evaluation-
       result schema -- the exact schema D3-16 forbids Phase 3 from entering. Handing this
       phase's evidence-validation code a `ContractBundle` handle would put that forbidden call
       one attribute access away. Gate B-1's AST sweep (plan 03-07) catches a literal call by
       name; it cannot remove the capability from an object holding one. (This module's own
       acceptance gate greps its own source for that method's name and the evaluation-result
       schema's filename and requires neither to appear here -- the names above are therefore
       described, not quoted, so this docstring does not trip its own gate.)

So this is a **new, adjacent, deliberately impure module**: it reads the two frozen contracts
schemas from disk on every call, resolves the cross-file `$ref` at
`wave2d_evidence_record.schema.json:62` through an explicit `referencing.Registry`, and exposes
error-list and exception-form validators plus freeze-pin digests. It is a loader over the frozen
schemas under `contracts/schemas/`, not a copy of them -- `tests.test_aa4_evidence_contract
.test_evidence_schema_matches_the_contract_freeze_pin` and
`test_no_duplicate_contracts_schema_exists_outside_the_frozen_bundle` are the checks that enforce
that claim; this docstring is not.

**The `$ref` vacuity trap.** `Draft202012Validator(evidence_schema).validate(record)` with no
registry *raises* `_WrappedReferencingError: Unresolvable` for any record that reaches the
`provenance` key at all -- including a well-formed one -- while a record *missing* `provenance`
validates cleanly under that same broken construction. A negative test of the form "a record
missing provenance is rejected" therefore passes against a validator that is structurally broken
for every well-formed record. `build_registry()` below is what closes that trap; every public
validator function in this module passes `registry=` explicitly.

**`format: "date-time"` is inert here, measured twice over.** `jsonschema`'s default
`Draft202012Validator` does not check the `format` keyword unless given a `FormatChecker`, and
even a `FormatChecker` would not recognise `date-time` as a registered format, because
`rfc3339-validator` is not an installed dependency of this project and must not become one (D-01;
adding it would edit `pyproject.toml`). No timestamp well-formedness claim may rest on this
schema's `collected_at_utc` fields validating; that shape is checked elsewhere by an explicit
character predicate (`aa4_live_runtime.py:363-402`'s pattern).

This module imports no first-party module -- in particular, never `hayes_verify.contracts` -- and
no network-capable module. It contains no promotion or evaluation-result construct: it validates
records, it never accepts, persists, or promotes them (`AUTHORITY.md`).
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Final

from jsonschema import Draft202012Validator
from referencing import Registry, Resource

CONTRACTS_SCHEMA_DIR: Final[Path] = (
    Path(__file__).resolve().parents[2] / "contracts" / "schemas"
)
CONTRACT_FREEZE_PATH: Final[Path] = (
    Path(__file__).resolve().parents[2] / "contracts" / "contract_freeze.json"
)

EVIDENCE_RECORD_SCHEMA_NAME: Final[str] = "wave2d_evidence_record.schema.json"
PROVENANCE_ENVELOPE_SCHEMA_NAME: Final[str] = "wave2d_provenance_envelope.schema.json"

EVIDENCE_RECORD_FREEZE_KEY: Final[str] = "evidence_record"
PROVENANCE_ENVELOPE_FREEZE_KEY: Final[str] = "provenance_envelope"

# G-8: the contracts schema requires `^EMS-CTRL-[0-9]{3}$` (wave2d_evidence_record.schema.json:36).
# `aa4_live_runtime.py:39`'s CONTROL_IDENTITY is the bare "CTRL-039" form, which is measurably
# rejected by that pattern. This is the translated, contracts-conformant form.
CONTROL_ID_EMS_FORM: Final[str] = "EMS-CTRL-039"

# Both `const` in the frozen schema (D3-12).
CONTRACT_VERSION: Final[str] = "1.0"
WAVE: Final[str] = "2D"


class SchemaPathOutsideContractsBundleError(RuntimeError):
    """Raised -- never swallowed -- when a schema name resolves outside `CONTRACTS_SCHEMA_DIR`.

    Raising here is deliberate, mirroring `UnsupportedGitVerbError`
    (`src/hayes_verify/aa4_git_object_provider.py:118-126`): a schema name that escapes the frozen
    bundle is a programming error at this module's own capability boundary, not a governance
    condition, so D-05's never-raise rule does not apply to it.
    """


def _read_schema_bytes(name: str) -> bytes:
    """Return the raw bytes of `CONTRACTS_SCHEMA_DIR / name`.

    Resolves the path first and asserts it lies inside the resolved `CONTRACTS_SCHEMA_DIR` before
    opening anything, raising `SchemaPathOutsideContractsBundleError` otherwise. This is the
    `_require_in_repo` discipline (`tests/test_aa4_launcher_purity.py:67-73`) applied at this
    module's own boundary, and the structural twin of
    `aa4_fixture_evidence_provider._require_in_fixture_dir` (plan 03-04).
    """
    resolved_dir = CONTRACTS_SCHEMA_DIR.resolve()
    candidate = (CONTRACTS_SCHEMA_DIR / name).resolve()
    if candidate != resolved_dir and resolved_dir not in candidate.parents:
        raise SchemaPathOutsideContractsBundleError(
            f"schema name resolved outside the frozen contracts bundle: {name!r} -> {candidate}"
        )
    return candidate.read_bytes()


def _load_schema(name: str) -> dict:
    return json.loads(_read_schema_bytes(name).decode("utf-8-sig"))


def frozen_schema_sha256(name: str) -> str:
    """sha256 of the loaded schema bytes -- what D3-27's freeze-pin test compares."""
    return hashlib.sha256(_read_schema_bytes(name)).hexdigest()


def pinned_schema_sha256(freeze_key: str) -> str:
    """The pin `contract_freeze.json` records for `freeze_key`, looked up by logical key (G-7).

    Never look this up by the `path` label -- `contract_freeze.json`'s `path` strings are stale
    (they read `schemas/contracts/...`, reversed from the real `contracts/schemas/...` layout) and
    must not be "fixed": they sit inside a hash-frozen file, and editing either breaks the freeze.
    """
    freeze = json.loads(CONTRACT_FREEZE_PATH.read_bytes().decode("utf-8-sig"))
    return freeze["contracts"][freeze_key]["sha256"]


def build_registry() -> Registry:
    """A `referencing.Registry` binding both frozen schema names to their loaded contents.

    This is the measured working form that resolves the cross-file `$ref` at
    `wave2d_evidence_record.schema.json:62` (`"provenance": {"$ref":
    "wave2d_provenance_envelope.schema.json"}`). The schemas are read from disk on every call
    rather than embedded as literals, because an embedded copy is precisely the parallel schema
    D3-27 forbids.
    """
    evidence_schema = _load_schema(EVIDENCE_RECORD_SCHEMA_NAME)
    provenance_schema = _load_schema(PROVENANCE_ENVELOPE_SCHEMA_NAME)
    return Registry().with_resources(
        [
            (PROVENANCE_ENVELOPE_SCHEMA_NAME, Resource.from_contents(provenance_schema)),
            (EVIDENCE_RECORD_SCHEMA_NAME, Resource.from_contents(evidence_schema)),
        ]
    )


def evidence_record_errors(record: dict) -> list[str]:
    """Validation messages for `record` against the frozen evidence-record schema.

    Returns `[]` for a valid record -- the positive-path assertion D3-14 requires. This is the
    form the fixture provider (plan 03-04) consumes, so a non-conformant record becomes a governed
    reason code rather than a raised exception (D-05).
    """
    evidence_schema = _load_schema(EVIDENCE_RECORD_SCHEMA_NAME)
    registry = build_registry()
    validator = Draft202012Validator(evidence_schema, registry=registry)
    return sorted(error.message for error in validator.iter_errors(record))


def validate_evidence_record(record: dict) -> None:
    """Validate `record` against the frozen evidence-record schema, raising on the first error.

    Provided for callers that want the exception form; the pure module never calls it (D-05).
    """
    evidence_schema = _load_schema(EVIDENCE_RECORD_SCHEMA_NAME)
    registry = build_registry()
    Draft202012Validator(evidence_schema, registry=registry).validate(record)


def contracts_provenance_errors(provenance: dict) -> list[str]:
    """Validation messages for `provenance` against the frozen contracts provenance-envelope
    schema alone -- the shape that *requires* `repository_path_or_url`, distinct from the governed
    envelope's `$defs/provenance` where that key is forbidden (D3-11).
    """
    provenance_schema = _load_schema(PROVENANCE_ENVELOPE_SCHEMA_NAME)
    validator = Draft202012Validator(provenance_schema)
    return sorted(error.message for error in validator.iter_errors(provenance))
