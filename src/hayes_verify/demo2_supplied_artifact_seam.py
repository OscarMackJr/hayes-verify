"""ACQ-01..04's supplied-artifact seam: the one acquisition form for the four non-repository,
non-platform evidence classes (service, organizational, application and EMS evidence).

**What this module is.** A zero-capability seam. An artifact the owner or EMS supplied arrives as
bytes at construction, together with the digest its supplier claims for it and a closed provenance
block. The seam recomputes the digest, refuses a mismatch, and emits the frozen six-field evidence
record whose `content_sha256` is the digest it recomputed itself -- never the one it was handed.

**Purity.** The import closure is `__future__`, `hashlib` and `typing`. There is no path, no file,
no network and no environment access: because the bytes arrive at construction, the module holds
no filesystem capability at all. `test_the_seam_import_closure_is_hashlib_and_typing_only` is the
enforcing check.

**It never parses content (D35-05).** The bytes are hashed and nothing else: they are not decoded,
split, loaded or read for any field. Deciding what an artifact *means* is a collector's concern in
a later phase, and a seam that interpreted bytes would invent a shape no real exemplar of these
artifacts supports. Construction reads the bytes exactly twice, for the exact-`bytes` type check
and for the sha256, and keeps only those two facts: the bytes are never stored on the instance
and never placed in the shared state, so no predicate or method can reach them (R35-G9).
`test_the_seam_holds_no_bytes_after_construction_or_call` enforces that at run time;
`test_the_seam_never_parses_artifact_content`,
`test_artifact_bytes_reach_only_the_digest_and_the_type_check` and
`test_the_artifact_bytes_are_unreachable_through_state_or_self` are the static checks, and
non-UTF-8 bytes are ingested cleanly as the proof that nothing decodes them. The shared state is
passed to a predicate only at the one `_SEAM_CHECKS` dispatch in `SuppliedArtifactSeam.__call__`,
and every registered predicate reads it only through constant keys;
`test_the_shared_state_reaches_only_the_registered_predicates` enforces this sentence.

**The EMS class takes this form and no other.** DESIGN-03 ruled the acquisition form of the EMS
class as the digest-bound supplied artifact, recorded as `SUPPLIED_ARTIFACT_FORM`.
`test_the_supplied_form_is_the_ruled_design_03_value` ties the constant to the ruling record.

**The evidence-authority disclosure (D35-01 through D35-04).** Every supplied seam emits a
disclosure computed by the pure function `evidence_authority_disclosure` from the EMS facts passed
in as data. The function hard-codes no value: the agreement it reports is a comparison of the four
strings it is handed, and the premise code it carries is passed through from the design record's
own disclosures. The class is never remapped to fit the disclosure.

Import allowlist: `__future__`, `hashlib` and `typing`.

Reproduction (never an unbound interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo2_supplied_artifact_seam.py
"""

from __future__ import annotations

import hashlib
from typing import Final, Mapping, Sequence  # noqa: UP035 -- the import allowlist is typing only

MODULE_NAME: Final[str] = "demo2_supplied_artifact_seam"

# The DESIGN-03 ruled value of the EMS acquisition fork.
SUPPLIED_ARTIFACT_FORM: Final[str] = "SUPPLIED_DIGEST_BOUND_ARTIFACT"

SUPPLIED_EVIDENCE_SOURCE_CLASSES: Final[tuple[str, ...]] = (
    "EMS_SERVICE_EVIDENCE",
    "EMS_ORGANIZATIONAL_EVIDENCE",
    "EMS_APPLICATION_EVIDENCE",
    "EMS_EMS_EVIDENCE",
)

# The one design-record slot of each class (`slots[0].slot_id` of its control row).
# `test_the_seam_slot_binding_equals_the_design_record` pins this to the record.
SLOT_ID_BY_CLASS: Final[dict[str, str]] = {
    "EMS_SERVICE_EVIDENCE": "S030_DR_TEST_RECORD",
    "EMS_ORGANIZATIONAL_EVIDENCE": "S052_ATTRIBUTION_RECORD",
    "EMS_APPLICATION_EVIDENCE": "S062_SCHEMA_INVENTORY",
    "EMS_EMS_EVIDENCE": "S075_EMS_SCAN_RECORD",
}

ACQUISITION_METHOD: Final[str] = "FIXTURE_SUPPLIED_ARTIFACT"
FIXTURE_SOURCE_PREFIX: Final[str] = "fixture:"

# The closed issuer enumeration (D35-06).
ISSUER_OWNER: Final[str] = "OWNER"
ISSUER_EMS: Final[str] = "EMS"
ISSUER_FIXTURE_SYNTHETIC: Final[str] = "FIXTURE_SYNTHETIC"
ISSUERS: Final[tuple[str, ...]] = (ISSUER_OWNER, ISSUER_EMS, ISSUER_FIXTURE_SYNTHETIC)

PROVENANCE_FIELDS: Final[tuple[str, ...]] = ("issuer", "supplied_by", "original_locator")

AGREE: Final[str] = "AGREE"
DISAGREE: Final[str] = "DISAGREE"

DISCLOSURE_VALUE_FIELDS: Final[tuple[str, ...]] = (
    "catalog_evidence_authority",
    "scope_registry_evidence_authority",
    "catalog_scope",
    "scope_registry_scope",
)

# The frozen six fields of `$defs/evidence_record`, in the schema's own order.
EVIDENCE_RECORD_FIELDS: Final[tuple[str, ...]] = (
    "evidence_record_id",
    "evidence_source_class",
    "source",
    "acquisition_method",
    "recorded_at_utc",
    "content_sha256",
)

_HEX_DIGITS: Final[str] = "0123456789abcdef"
_DIGITS: Final[str] = "0123456789"
_SLOT_ALPHABET: Final[str] = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_"
_SHA256_HEX_LENGTH: Final[int] = 64
_SOURCE_MAX_LENGTH: Final[int] = 400
_TIMESTAMP_LENGTH: Final[int] = 20

# The seven seam refusal codes, each a constant whose value equals its own name.
SUPPLIED_ARTIFACT_CLASS_NOT_SUPPLIED: Final[str] = "SUPPLIED_ARTIFACT_CLASS_NOT_SUPPLIED"
SUPPLIED_ARTIFACT_NOT_BYTES: Final[str] = "SUPPLIED_ARTIFACT_NOT_BYTES"
SUPPLIED_ARTIFACT_DIGEST_MALFORMED: Final[str] = "SUPPLIED_ARTIFACT_DIGEST_MALFORMED"
SUPPLIED_ARTIFACT_DIGEST_MISMATCH: Final[str] = "SUPPLIED_ARTIFACT_DIGEST_MISMATCH"
SUPPLIED_ARTIFACT_PROVENANCE_INCOMPLETE: Final[str] = "SUPPLIED_ARTIFACT_PROVENANCE_INCOMPLETE"
SUPPLIED_ARTIFACT_ISSUER_UNKNOWN: Final[str] = "SUPPLIED_ARTIFACT_ISSUER_UNKNOWN"
SUPPLIED_ARTIFACT_RECORD_FIELDS_MALFORMED: Final[str] = "SUPPLIED_ARTIFACT_RECORD_FIELDS_MALFORMED"

# The enforced chain, walked through `globals()` so a rebinding of a predicate is observed at call
# time. The class comes first because every later position is about an artifact of a class this
# seam serves. The bytes type precedes the digest positions because hashing is only defined over
# bytes and the digest comparison must fail closed otherwise. A malformed digest precedes the
# mismatch so a digest that is not a digest at all is reported as that, not as a mismatch.
# Provenance completeness precedes the issuer position because an issuer can only be judged once
# the block that carries it is known to be a block. The record fields come last: they describe the
# record the seam will emit, which only has meaning once the artifact itself is accepted.
_SEAM_CHECKS: Final[tuple[tuple[str, str], ...]] = (
    (SUPPLIED_ARTIFACT_CLASS_NOT_SUPPLIED, "_class_is_a_supplied_class"),
    (SUPPLIED_ARTIFACT_NOT_BYTES, "_artifact_is_bytes"),
    (SUPPLIED_ARTIFACT_DIGEST_MALFORMED, "_supplied_digest_is_well_formed"),
    (SUPPLIED_ARTIFACT_DIGEST_MISMATCH, "_recomputed_digest_matches"),
    (SUPPLIED_ARTIFACT_PROVENANCE_INCOMPLETE, "_provenance_is_complete"),
    (SUPPLIED_ARTIFACT_ISSUER_UNKNOWN, "_issuer_is_in_the_closed_set"),
    (SUPPLIED_ARTIFACT_RECORD_FIELDS_MALFORMED, "_record_fields_are_well_formed"),
)

# Derived from the enforced chain by comprehension, never a second literal.
SEAM_REFUSAL_CODES: Final[tuple[str, ...]] = tuple(code for code, _predicate in _SEAM_CHECKS)


# ---------------------------------------------------------------------------------------------
# Chain predicates. Every one takes the one state dict and is total.
# ---------------------------------------------------------------------------------------------


def _all_in(text: object, alphabet: str) -> bool:
    """`text` is a non-empty string every character of which is in `alphabet`."""
    if not isinstance(text, str) or not text:
        return False
    return all(character in alphabet for character in text)


def _class_is_a_supplied_class(state: dict) -> bool:
    """The requested class is one of the four this seam serves."""
    value = state.get("evidence_source_class")
    return isinstance(value, str) and value in SUPPLIED_EVIDENCE_SOURCE_CLASSES


def _artifact_is_bytes(state: dict) -> bool:
    """The artifact is `bytes` exactly: a `bytearray` or a `str` is refused, because a mutable or
    text value is not the immutable byte string a digest binds. The fact is taken once at
    construction; the bytes themselves never reach the state (R35-G9)."""
    return state.get("artifact_is_bytes") is True


def _supplied_digest_is_well_formed(state: dict) -> bool:
    """The supplied digest is sixty-four lowercase hex characters."""
    digest = state.get("supplied_digest")
    if not isinstance(digest, str) or len(digest) != _SHA256_HEX_LENGTH:
        return False
    return all(character in _HEX_DIGITS for character in digest)


def _recomputed_digest_matches(state: dict) -> bool:
    """The sha256 recomputed over the supplied bytes at construction equals the supplied digest.
    Fails closed: when the bytes are not `bytes` no digest was recomputed (R35-G9)."""
    recomputed = state.get("recomputed_digest")
    digest = state.get("supplied_digest")
    if not isinstance(recomputed, str) or not isinstance(digest, str):
        return False
    return recomputed == digest


def _value_is_structural(value: object) -> bool:
    """`value` is a non-empty string whose first and last characters are not whitespace and which
    holds no carriage return, line feed, tab, C0 control character or DEL. The orchestrator
    restates this predicate; `test_the_structural_predicates_equal_the_contract_pattern` pins
    both to the closed output contract."""
    if not isinstance(value, str) or not value:
        return False
    if value[0].isspace() or value[-1].isspace():
        return False
    return all(
        character not in "\r\n\t" and ord(character) >= 32 and ord(character) != 127
        for character in value
    )


def _provenance_is_complete(state: dict) -> bool:
    """The provenance is a Mapping whose key set is exactly the three fields, each value a
    structural string (no edge whitespace, no control character). Enforced by
    `test_provenance_with_edge_whitespace_or_a_control_character_is_refused` and the
    `_value_is_structural` condition leg."""
    provenance = state.get("provenance")
    if not isinstance(provenance, Mapping):
        return False
    if set(provenance) != set(PROVENANCE_FIELDS):
        return False
    for field in PROVENANCE_FIELDS:
        value = provenance[field]
        if not isinstance(value, str):
            return False
        if not _value_is_structural(value):
            return False
    return True


def _issuer_is_in_the_closed_set(state: dict) -> bool:
    """The provenance issuer is a member of `ISSUERS`."""
    provenance = state.get("provenance")
    if not isinstance(provenance, Mapping):
        return False
    issuer = provenance.get("issuer")
    return isinstance(issuer, str) and issuer in ISSUERS


def _timestamp_is_utc_shaped(value: object) -> bool:
    """`YYYY-MM-DDTHH:MM:SSZ`, checked character by character."""
    if not isinstance(value, str) or len(value) != _TIMESTAMP_LENGTH:
        return False
    separators = {4: "-", 7: "-", 10: "T", 13: ":", 16: ":", 19: "Z"}
    for index, character in enumerate(value):
        if index in separators:
            if character != separators[index]:
                return False
        elif character not in _DIGITS:
            return False
    return True


def _source_is_a_fixture_locator(value: object) -> bool:
    """A fixture-marked source of at most 400 characters with no whitespace or control character."""
    if not isinstance(value, str) or not value.startswith(FIXTURE_SOURCE_PREFIX):
        return False
    if len(value) <= len(FIXTURE_SOURCE_PREFIX) or len(value) > _SOURCE_MAX_LENGTH:
        return False
    for character in value:
        if character.isspace() or ord(character) < 32 or ord(character) == 127:
            return False
    return True


def _record_fields_are_well_formed(state: dict) -> bool:
    """The record id, timestamp, source and slot id the seam will emit are well formed."""
    record_id = state.get("evidence_record_id")
    if not isinstance(record_id, str) or len(record_id) != 7 or not record_id.startswith("EV-"):
        return False
    if not all(character in _DIGITS for character in record_id[3:]):
        return False
    if not _timestamp_is_utc_shaped(state.get("recorded_at_utc")):
        return False
    if not _source_is_a_fixture_locator(state.get("source")):
        return False
    return _slot_is_bound_to_the_class(state.get("slot_id"), state.get("evidence_source_class"))


def _slot_is_bound_to_the_class(slot_id: object, evidence_source_class: object) -> bool:
    """For one of the four classes, the slot id is that class's design-record slot, so an
    artifact can never be filed under another class's slot (CR35-01). For any other class the old
    shape check stands, so position 1 alone refuses that class. Total: an unhashable class is
    never looked up. Enforced by `test_a_slot_other_than_the_class_design_slot_is_refused`."""
    if isinstance(evidence_source_class, str) and evidence_source_class in SLOT_ID_BY_CLASS:
        return slot_id == SLOT_ID_BY_CLASS[evidence_source_class]
    return _all_in(slot_id, _SLOT_ALPHABET)


# ---------------------------------------------------------------------------------------------
# The evidence-authority disclosure
# ---------------------------------------------------------------------------------------------


def evidence_authority_disclosure(
    *,
    catalog_evidence_authority: object,
    scope_registry_evidence_authority: object,
    catalog_scope: object,
    scope_registry_scope: object,
    premise_codes: object,
) -> dict:
    """The disclosure of whether EMS's two sources agree on a control's authority and scope.

    Pure and total: it never raises, mutates nothing and hard-codes no value. `AGREE` only when all
    four inputs are strings and both pairs are equal; any other input, including a non-string,
    reports `DISAGREE`. `premise_codes` is passed through as a tuple of its string members in
    order, `()` for a non-sequence or a bare string.
    """
    values = (
        catalog_evidence_authority,
        scope_registry_evidence_authority,
        catalog_scope,
        scope_registry_scope,
    )
    all_strings = all(isinstance(value, str) for value in values)
    agree = (
        all_strings
        and catalog_evidence_authority == scope_registry_evidence_authority
        and catalog_scope == scope_registry_scope
    )
    if isinstance(premise_codes, Sequence) and not isinstance(premise_codes, (str, bytes)):
        codes = tuple(code for code in premise_codes if isinstance(code, str))
    else:
        codes = ()
    return {
        "catalog_evidence_authority": catalog_evidence_authority,
        "scope_registry_evidence_authority": scope_registry_evidence_authority,
        "catalog_scope": catalog_scope,
        "scope_registry_scope": scope_registry_scope,
        "evidence_authority_agreement": AGREE if agree else DISAGREE,
        "premise_codes": codes,
    }


# ---------------------------------------------------------------------------------------------
# The seam
# ---------------------------------------------------------------------------------------------


class SuppliedArtifactSeam:
    """A zero-argument-callable seam over one supplied artifact.

    Construction stores its arguments except the artifact bytes, of which it keeps only two
    facts: whether they are exactly `bytes` and, if so, their sha256 (R35-G9, D35-05). It
    performs no check; the call performs every check and never raises. The returned envelope
    carries the evidence-authority disclosure on every path, refused or not (D35-04).
    """

    def __init__(
        self,
        *,
        evidence_source_class: object,
        slot_id: object,
        artifact_bytes: object,
        supplied_digest: object,
        provenance: object,
        evidence_record_id: object,
        recorded_at_utc: object,
        source: object,
        ems_facts: object,
        premise_codes: object,
    ) -> None:
        self._evidence_source_class = evidence_source_class
        self._slot_id = slot_id
        is_exact_bytes = type(artifact_bytes) is bytes
        self._artifact_is_exact_bytes = is_exact_bytes
        self._recomputed_digest = (
            hashlib.sha256(artifact_bytes).hexdigest() if is_exact_bytes else None
        )
        self._supplied_digest = supplied_digest
        self._provenance = dict(provenance) if isinstance(provenance, Mapping) else provenance
        self._evidence_record_id = evidence_record_id
        self._recorded_at_utc = recorded_at_utc
        self._source = source
        self._ems_facts = ems_facts
        self._premise_codes = premise_codes

    def _disclosure(self) -> dict:
        facts = self._ems_facts
        values = {
            field: (facts.get(field) if isinstance(facts, Mapping) else None)
            for field in DISCLOSURE_VALUE_FIELDS
        }
        return evidence_authority_disclosure(premise_codes=self._premise_codes, **values)

    def __call__(self) -> dict:
        state = {
            "evidence_source_class": self._evidence_source_class,
            "slot_id": self._slot_id,
            "artifact_is_bytes": self._artifact_is_exact_bytes,
            "recomputed_digest": self._recomputed_digest,
            "supplied_digest": self._supplied_digest,
            "provenance": self._provenance,
            "evidence_record_id": self._evidence_record_id,
            "recorded_at_utc": self._recorded_at_utc,
            "source": self._source,
        }
        namespace = globals()
        checks: list[dict] = []
        for code, predicate in _SEAM_CHECKS:
            answer = bool(namespace[predicate](state))
            checks.append({"code": code, "predicate": predicate, "answer": answer})
        reasons = tuple(entry["code"] for entry in checks if not entry["answer"])
        refused = reasons[0] if reasons else None

        records: tuple = ()
        provenance: dict | None = None
        if refused is None:
            # The digest recomputed at construction, never copied from the supplied one.
            records = (
                {
                    "evidence_record_id": self._evidence_record_id,
                    "evidence_source_class": self._evidence_source_class,
                    "source": self._source,
                    "acquisition_method": ACQUISITION_METHOD,
                    "recorded_at_utc": self._recorded_at_utc,
                    "content_sha256": self._recomputed_digest,
                },
            )
            provenance = {field: self._provenance[field] for field in PROVENANCE_FIELDS}
        return {
            "evidence_source_class": self._evidence_source_class,
            "slot_id": self._slot_id,
            "acquisition_form": SUPPLIED_ARTIFACT_FORM,
            "records": records,
            "unreadable_items": (),
            "read_error": None,
            "refused": refused,
            "refusal_reasons": reasons,
            "checks": tuple(checks),
            "provenance": provenance,
            "disclosure": self._disclosure(),
        }
