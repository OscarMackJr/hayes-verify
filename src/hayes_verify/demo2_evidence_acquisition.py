"""ACQ-05's six-class evidence-acquisition orchestrator: a pure, capability-free composition of
eight seams, returning one status per evidence-source class.

**What it adds to the two-class orchestrator.** The two-class orchestrator in
`demo1a_evidence_acquisition.py` (never edited, never imported here) refuses a whole acquisition
for any single failure and reaches only two classes. This module walks all six classes and gives
each its own status, so one class failing never hides another's result (D35-09). Three statuses
are deliberately distinct, because collapsing any two is how an acquisition gap turns into an
evaluation conclusion in a later phase (D35-10):

- `SOURCE_UNAVAILABLE` -- the class's seam raised, answered with a non-mapping, reported a read
  error, or answered with a malformed envelope. Nothing is known about the class.
- `ACQUISITION_INCOMPLETE` -- the seam answered cleanly but declared items it could not read, or
  returned fewer records than the class's minimum count.
- `EVIDENCE_MISSING` -- the seam answered cleanly, declared nothing unreadable, and returned no
  record at all.

**Whole-run refusal is limited to three run-structural checks.** An unresolved target, an unusable
profile and unusable minimum counts refuse the run, and every class is then reported
`CLASS_NOT_WALKED_RUN_REFUSED`. Nothing else refuses the run: a wrong-class record refuses only
its own class (D35-11), its records are dropped, and the stamped class is never changed.

**Precedence decision (research A2).** The class chain follows the two-class orchestrator's
documented order (marker, shape, class, uniqueness) after the "did the seam answer" positions,
then the supplied metadata, the commit binding, and last the two completeness positions. Wrong-class
or malformed evidence is therefore never counted toward completeness, and a seam that raised can
never read as missing.

**Deliberate divergence from D24-09 (Pitfall 6).** In the two-class orchestrator a partial
`missing_paths` is a disclosure only. Here any declared unreadable or missing item makes the class
`ACQUISITION_INCOMPLETE`, because D35-10 requires a complete acquisition and an incomplete one to
be told apart.

**The D24-10 commit binding is kept (research A3).** The repository class's envelope must report
the commit the target contract names.

**R35-P2: observations are opaque digest references.** Every kept record yields one observation
holding its record id, its `content_sha256` and the kind `OPAQUE_DIGEST_REFERENCE`. No fact is
extracted from any artifact. `observation_binding_problems` checks the correspondence.

**Record-id uniqueness counts only record-keeping classes (R35-G2, CR35-08).** The class chain is
walked in two passes (`_walk_classes`): every predicate but uniqueness first, then uniqueness over
the record ids of the other classes that keep their records (status `ACQUIRED` or
`ACQUISITION_INCOMPLETE` once uniqueness is set aside). An unavailable, refused, unmarked,
malformed or wrong-class class therefore never changes another class's status (D35-09, D35-11).
A class that does not keep its records but whose own records collide with a keeper's can itself
read `EVIDENCE_RECORD_ID_NOT_UNIQUE`, because position 6 precedes positions 7 and 8; the keeper is
never changed. Each predicate is still called exactly once per class. Intra-class repeats are
judged in pass A (R35-G4, CR35R2-W1), so a class whose own records repeat an id is not a keeper
and its ids never reach another class; keepers that share an id both read
`EVIDENCE_RECORD_ID_NOT_UNIQUE`. The enforcing checks are
`test_a_class_that_drops_its_records_never_refuses_another_by_record_id`,
`test_an_internal_duplicate_never_refuses_another_class` and
`test_each_35_08_condition_is_load_bearing`.

**Structural values (R35-G1, CR35-02, CR35-05, CR35-06).** A provenance value or a declared item
is structural when it is a non-empty string with no edge whitespace and no control character;
`_value_is_structural` restates the seam's predicate. A class that is empty carries provenance
only when it is `None` or sound, and a seam whose `refusal_reasons` are not empty while `refused`
is `None` is refused at position 2, never read as missing. The enforcing checks are
`test_provenance_that_is_not_structural_is_refused`,
`test_provenance_on_an_empty_class_is_none_or_sound`,
`test_a_declared_item_that_is_not_structural_is_source_unavailable` and
`test_refusal_reasons_without_a_refusal_are_refused`.

**Supplied metadata at position 7 (R35-G1, CR35-01, 03, 04, 07).** A supplied class's envelope
carries its class's one design slot, the ruled acquisition form and its own class; its disclosure
values are structural and within the contract caps (23 and 12), its premise codes match the code
shape, and its agreement equals the one its four values recompute to. The enforcing checks are
`test_a_slot_other_than_the_design_slot_is_refused`,
`test_a_disclosure_value_outside_the_contract_is_refused`,
`test_a_premise_code_outside_the_code_shape_is_refused`,
`test_an_agreement_that_contradicts_its_values_is_refused` and
`test_an_envelope_that_is_not_the_supplied_form_is_refused`.

**Totality (R35-G4, CR35R2-W2).** Every seam answer is copied once at `_call_seam` into plain
values without calling any of its methods. Nesting deeper than 64 levels, and any value that is
not a plain `None`, `bool`, `int`, `float`, `str`, `dict`, `list` or `tuple`, becomes an
`_Unrepresentable` that fails every check closed. The copy is memoised by identity and depth
together (R35-G8, CR35R4-W1), so a memo hit returns exactly what a fresh copy at that depth
would: each container is copied at most once per nesting level, the copy never depends on key
order or on where a shared container is first reached, and a shared or cyclic answer costs at
most 64 copies of each container;
any exception raised while copying makes the class `SOURCE_UNAVAILABLE` with
`SOURCE_FAILURE_ENVELOPE_MALFORMED` (R35-G6, CR35R3-W1). The enforcing checks are
`test_a_shared_or_cyclic_seam_answer_is_copied_in_bounded_work`,
`test_a_failure_inside_the_boundary_copy_never_makes_the_acquisition_raise`,
`test_a_shared_container_keeps_its_status_whatever_its_first_depth`,
`test_the_boundary_copy_is_independent_of_key_order`,
`test_a_hostile_declared_item_never_makes_the_acquisition_raise`,
`test_a_hostile_seam_answer_never_makes_the_acquisition_raise`,
`test_the_orchestrator_never_calls_a_method_of_a_raw_seam_answer` and
`test_a_hostile_seam_answer_yields_a_contract_valid_output`.

**Purity.** The import closure is `__future__` and `typing`. This module imports no provider and
neither of the two earlier orchestrators: providers reach it only by injection, as zero-argument
seams, from the test layer (R35-P2, D35-12). The constants it shares with the supplied-artifact
seam are restated here, and a test pins their equality, because importing that module would widen
this one's closure.

This module assigns no per-control outcome. No status value is a member of the package's
per-control result vocabulary.

Import allowlist: `__future__` and `typing`.

Reproduction (never an unbound interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo2_evidence_acquisition.py
"""

from __future__ import annotations

from typing import Final, Mapping, Protocol  # noqa: UP035 -- the import allowlist is typing only

MODULE_NAME: Final[str] = "demo2_evidence_acquisition"
SCHEMA_VERSION: Final[str] = "1.0.0"
MODE: Final[str] = "FIXTURES_ONLY"

FIXTURE_SOURCE_PREFIX: Final[str] = "fixture:"

# The frozen six required fields of `$defs/evidence_record`, in the schema's own order.
EVIDENCE_RECORD_REQUIRED_FIELDS: Final[tuple[str, ...]] = (
    "evidence_record_id",
    "evidence_source_class",
    "source",
    "acquisition_method",
    "recorded_at_utc",
    "content_sha256",
)

_HEX_DIGITS: Final[str] = "0123456789abcdef"
_DIGITS: Final[str] = "0123456789"
_UPPER: Final[str] = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
_CODE_ALPHABET: Final[str] = _UPPER + _DIGITS + "_"
_SHA256_HEX_LENGTH: Final[int] = 64
_SOURCE_MAX_LENGTH: Final[int] = 400
_TIMESTAMP_LENGTH: Final[int] = 20

REPOSITORY_EVIDENCE_SOURCE_CLASS: Final[str] = "EMS_REPOSITORY_EVIDENCE"
SIX_EVIDENCE_SOURCE_CLASSES: Final[tuple[str, ...]] = (
    "EMS_REPOSITORY_EVIDENCE",
    "EMS_PLATFORM_EVIDENCE",
    "EMS_SERVICE_EVIDENCE",
    "EMS_ORGANIZATIONAL_EVIDENCE",
    "EMS_APPLICATION_EVIDENCE",
    "EMS_EMS_EVIDENCE",
)
SUPPLIED_EVIDENCE_SOURCE_CLASSES: Final[tuple[str, ...]] = SIX_EVIDENCE_SOURCE_CLASSES[2:]
SUPPLIED_ISSUERS: Final[tuple[str, ...]] = ("OWNER", "EMS", "FIXTURE_SYNTHETIC")
SUPPLIED_PROVENANCE_FIELDS: Final[tuple[str, ...]] = (
    "issuer",
    "supplied_by",
    "original_locator",
)
_DISCLOSURE_VALUE_FIELDS: Final[tuple[str, ...]] = (
    "catalog_evidence_authority",
    "scope_registry_evidence_authority",
    "catalog_scope",
    "scope_registry_scope",
)
AGREE: Final[str] = "AGREE"
DISAGREE: Final[str] = "DISAGREE"

# The DESIGN-03 acquisition form and each supplied class's one design-record slot, restated here
# (this module never imports the seam or the design record) and pinned to both by
# `test_the_restated_slot_and_form_bindings_equal_their_sources`.
SUPPLIED_ARTIFACT_FORM: Final[str] = "SUPPLIED_DIGEST_BOUND_ARTIFACT"
SUPPLIED_SLOT_ID_BY_CLASS: Final[dict[str, str]] = {
    "EMS_SERVICE_EVIDENCE": "S030_DR_TEST_RECORD",
    "EMS_ORGANIZATIONAL_EVIDENCE": "S052_ATTRIBUTION_RECORD",
    "EMS_APPLICATION_EVIDENCE": "S062_SCHEMA_INVENTORY",
    "EMS_EMS_EVIDENCE": "S075_EMS_SCAN_RECORD",
}
# The closed output contract's caps on a disclosure value (D35-14);
# `test_the_disclosure_caps_are_the_contract_caps` reads them from the committed schema.
_AUTHORITY_VALUE_MAX_LENGTH: Final[int] = 23
_SCOPE_VALUE_MAX_LENGTH: Final[int] = 12

ACQUIRED: Final[str] = "ACQUIRED"
CLASS_NOT_WALKED_RUN_REFUSED: Final[str] = "CLASS_NOT_WALKED_RUN_REFUSED"
RUN_ACCEPTED: Final[str] = "RUN_ACCEPTED"
RUN_REFUSED: Final[str] = "RUN_REFUSED"
SEAM_REFUSAL_NOT_A_CODE: Final[str] = "SEAM_REFUSAL_NOT_A_CODE"
OBSERVATION_KIND_OPAQUE_DIGEST_REFERENCE: Final[str] = "OPAQUE_DIGEST_REFERENCE"

SOURCE_FAILURE_SEAM_RAISED: Final[str] = "SOURCE_FAILURE_SEAM_RAISED"
SOURCE_FAILURE_ANSWER_NOT_A_MAPPING: Final[str] = "SOURCE_FAILURE_ANSWER_NOT_A_MAPPING"
SOURCE_FAILURE_READ_ERROR: Final[str] = "SOURCE_FAILURE_READ_ERROR"
SOURCE_FAILURE_ENVELOPE_MALFORMED: Final[str] = "SOURCE_FAILURE_ENVELOPE_MALFORMED"
SOURCE_FAILURE_KINDS: Final[tuple[str, ...]] = (
    SOURCE_FAILURE_SEAM_RAISED,
    SOURCE_FAILURE_ANSWER_NOT_A_MAPPING,
    SOURCE_FAILURE_READ_ERROR,
    SOURCE_FAILURE_ENVELOPE_MALFORMED,
)

# Whole-run refusal codes (D35-09).
EVIDENCE_TARGET_NOT_RESOLVED: Final[str] = "EVIDENCE_TARGET_NOT_RESOLVED"
EVIDENCE_PROFILE_UNUSABLE: Final[str] = "EVIDENCE_PROFILE_UNUSABLE"
EVIDENCE_MINIMUM_COUNTS_UNUSABLE: Final[str] = "EVIDENCE_MINIMUM_COUNTS_UNUSABLE"

# Per-class codes.
SOURCE_UNAVAILABLE: Final[str] = "SOURCE_UNAVAILABLE"
EVIDENCE_ARTIFACT_REFUSED: Final[str] = "EVIDENCE_ARTIFACT_REFUSED"
EVIDENCE_RECORD_NOT_FIXTURE_MARKED: Final[str] = "EVIDENCE_RECORD_NOT_FIXTURE_MARKED"
EVIDENCE_RECORD_MALFORMED: Final[str] = "EVIDENCE_RECORD_MALFORMED"
EVIDENCE_WRONG_CLASS: Final[str] = "EVIDENCE_WRONG_CLASS"
EVIDENCE_RECORD_ID_NOT_UNIQUE: Final[str] = "EVIDENCE_RECORD_ID_NOT_UNIQUE"
EVIDENCE_SUPPLIED_METADATA_MALFORMED: Final[str] = "EVIDENCE_SUPPLIED_METADATA_MALFORMED"
EVIDENCE_REPOSITORY_COMMIT_MISMATCH: Final[str] = "EVIDENCE_REPOSITORY_COMMIT_MISMATCH"
ACQUISITION_INCOMPLETE: Final[str] = "ACQUISITION_INCOMPLETE"
EVIDENCE_MISSING: Final[str] = "EVIDENCE_MISSING"

# The run chain: the three run-structural checks, and nothing else refuses a whole run. The target
# comes first because without a resolved target there is nothing to acquire evidence about; the
# profile second because it names what is to be acquired; the minimum counts last because they
# only have meaning once there is a run to count for.
_RUN_CHECKS: Final[tuple[tuple[str, str], ...]] = (
    (EVIDENCE_TARGET_NOT_RESOLVED, "_target_resolved"),
    (EVIDENCE_PROFILE_UNUSABLE, "_profile_usable"),
    (EVIDENCE_MINIMUM_COUNTS_UNUSABLE, "_minimum_counts_usable"),
)
RUN_REFUSAL_CODES: Final[tuple[str, ...]] = tuple(code for code, _predicate in _RUN_CHECKS)

# The class chain, walked once per class over that class's own state, first-match-wins. Position 1
# establishes the seam answered at all, so a seam that raised can never read as missing. Positions
# 2 through 6 are the two-class orchestrator's documented order after that: the seam's own refusal,
# the fixture marker, the shape, the class, uniqueness -- so wrong-class or malformed evidence is
# never counted toward completeness. Position 7 checks the supplied metadata, which is only
# meaningful over well-formed records. Position 8 is the D24-10 commit binding. Positions 9 and 10
# are completeness, last, because both are statements about records already known to be sound.
_CLASS_CHECKS: Final[tuple[tuple[str, str], ...]] = (
    (SOURCE_UNAVAILABLE, "_class_seam_answered"),
    (EVIDENCE_ARTIFACT_REFUSED, "_class_seam_refused_nothing"),
    (EVIDENCE_RECORD_NOT_FIXTURE_MARKED, "_every_class_record_is_fixture_marked"),
    (EVIDENCE_RECORD_MALFORMED, "_every_class_record_is_well_formed"),
    (EVIDENCE_WRONG_CLASS, "_every_class_record_carries_this_class"),
    (EVIDENCE_RECORD_ID_NOT_UNIQUE, "_every_class_record_id_is_unique"),
    (EVIDENCE_SUPPLIED_METADATA_MALFORMED, "_supplied_metadata_is_well_formed"),
    (EVIDENCE_REPOSITORY_COMMIT_MISMATCH, "_class_commit_binding_holds"),
    (ACQUISITION_INCOMPLETE, "_class_acquisition_is_complete"),
    (EVIDENCE_MISSING, "_class_has_records"),
)
CLASS_REFUSAL_CODES: Final[tuple[str, ...]] = tuple(code for code, _predicate in _CLASS_CHECKS)

CLASS_STATUSES: Final[tuple[str, ...]] = (
    (ACQUIRED,) + CLASS_REFUSAL_CODES + (CLASS_NOT_WALKED_RUN_REFUSED,)
)

# A class keeps its records only in these two statuses.
_RECORD_KEEPING_STATUSES: Final[tuple[str, ...]] = (ACQUIRED, ACQUISITION_INCOMPLETE)


# ---------------------------------------------------------------------------------------------
# The seams. Zero-argument, so this module holds no path, file or network capability.
# ---------------------------------------------------------------------------------------------


class ProfileProvider(Protocol):
    """Zero-argument callable returning the profile as a dict (`controls`, each with a
    `control_id` and exactly one `evidence_source_classes` member)."""

    def __call__(self) -> dict:
        ...


class TargetProvider(Protocol):
    """Zero-argument callable returning the resolved-target report as a dict (`refusal`,
    `repository_name`, `commit_sha`)."""

    def __call__(self) -> dict:
        ...


class RepositoryEvidenceProvider(Protocol):
    """Zero-argument callable returning the repository envelope as a dict (`records`,
    `missing_paths`, `read_error`, `commit_sha`)."""

    def __call__(self) -> dict:
        ...


class PlatformEvidenceProvider(Protocol):
    """Zero-argument callable returning the platform envelope as a dict (`records`,
    `read_error`)."""

    def __call__(self) -> dict:
        ...


class SuppliedEvidenceProvider(Protocol):
    """Zero-argument callable returning a supplied-artifact envelope as a dict (`records`,
    `unreadable_items`, `read_error`, `refused`, `slot_id`, `provenance`, `disclosure`)."""

    def __call__(self) -> dict:
        ...


_PLAIN_DEPTH_LIMIT: Final[int] = 64


class _Unrepresentable:
    """What a seam value that is not a plain value becomes at the boundary. It has no method but
    `__init__`, so equality and hash are identity and it fails every check closed. Exercised by
    `test_a_hostile_seam_answer_never_makes_the_acquisition_raise` and
    `test_a_hostile_declared_item_never_makes_the_acquisition_raise`."""

    __slots__ = ("type_name",)

    def __init__(self, type_name: str) -> None:
        self.type_name = type_name


def _type_name_of(value: object) -> str:
    """The name of `value`'s type as a structural exact string, or `unnamed` when reading it
    raises or it is not a structural string. A metaclass may make `__name__` raise. Enforced by
    `test_a_hostile_seam_answer_never_makes_the_acquisition_raise`."""
    try:
        name = type(value).__name__
    except Exception:  # noqa: BLE001 -- a hostile metaclass must never propagate
        return "unnamed"
    if issubclass(type(name), str):
        copied = str.__str__(name)
        if _value_is_structural(copied):
            return copied
    return "unnamed"


def _plain_key(key: object) -> object:
    """A mapping key as a plain value: `None` and exact `bool`, `int`, `float` are kept, a string
    becomes an exact copy, anything else an `_Unrepresentable`. No method of `key` is called."""
    kind = type(key)
    if key is None or kind is bool or kind is int or kind is float:
        return key
    if issubclass(kind, str):
        return str.__str__(key)
    return _Unrepresentable(_type_name_of(key))


def _plain(value: object, depth: int, copied: dict[tuple[int, int], object]) -> object:
    """Copy a seam answer into exact builtin values without calling any method of it (R35-G4,
    CR35R2-W2). Containers are read through the builtin base-class slots, so an overridden method
    never runs; nesting past `_PLAIN_DEPTH_LIMIT` and any value that is not a plain `None`, `bool`,
    `int`, `float`, `str`, `dict`, `list` or `tuple` becomes an `_Unrepresentable`. The copy is
    memoised in `copied` by identity and depth together (R35-G6, CR35R3-W1; R35-G8, CR35R4-W1).
    The result depends only on the value and the depth, so a memo hit returns exactly what a fresh
    copy at that depth would: each container is copied at most once per nesting level, the copy
    never depends on key order, and a shared or cyclic answer costs at most `_PLAIN_DEPTH_LIMIT`
    copies of each container. Enforced by
    `test_a_shared_or_cyclic_seam_answer_is_copied_in_bounded_work`,
    `test_a_shared_container_keeps_its_status_whatever_its_first_depth`,
    `test_the_boundary_copy_is_independent_of_key_order`,
    `test_a_hostile_seam_answer_never_makes_the_acquisition_raise` and
    `test_a_hostile_declared_item_never_makes_the_acquisition_raise`."""
    kind = type(value)
    if value is None or kind is bool or kind is int or kind is float:
        return value
    if issubclass(kind, str):
        return str.__str__(value)
    if depth >= _PLAIN_DEPTH_LIMIT:
        return _Unrepresentable(_type_name_of(value))
    if not (issubclass(kind, dict) or issubclass(kind, list) or issubclass(kind, tuple)):
        return _Unrepresentable(_type_name_of(value))
    memo_key = (id(value), depth)
    if memo_key in copied:
        return copied[memo_key]
    result: object
    if issubclass(kind, dict):
        result = {
            _plain_key(key): _plain(item, depth + 1, copied)
            for key, item in dict.items(value)
        }
    elif issubclass(kind, list):
        result = [_plain(item, depth + 1, copied) for item in list.__iter__(value)]
    else:
        result = tuple(_plain(item, depth + 1, copied) for item in tuple.__iter__(value))
    copied[memo_key] = result
    return result


def _call_seam(seam: object) -> tuple[object, str | None]:
    """Call `seam` and never let anything it raises escape. The second member is the source
    failure kind: `SOURCE_FAILURE_SEAM_RAISED` for any `Exception`,
    `SOURCE_FAILURE_ANSWER_NOT_A_MAPPING` for a non-dict answer, and
    `SOURCE_FAILURE_ENVELOPE_MALFORMED` when copying the answer raises any `Exception`
    (`MemoryError` and `RecursionError` included). A dict answer is copied once into plain values
    by `_plain` (the boundary copy, inside this guard), so no later step calls a method of the
    answer. Enforced by
    `test_a_failure_inside_the_boundary_copy_never_makes_the_acquisition_raise`."""
    try:
        result = seam()  # type: ignore[operator]
    except Exception as exc:  # noqa: BLE001 -- a seam exception must never propagate
        return {"seam_exception_type": _type_name_of(exc)}, SOURCE_FAILURE_SEAM_RAISED
    if not issubclass(type(result), dict):
        return {"seam_result_type": _type_name_of(result)}, SOURCE_FAILURE_ANSWER_NOT_A_MAPPING
    try:
        return _plain(result, 0, {}), None
    except Exception:  # noqa: BLE001 -- a failure while copying must never propagate
        return {"seam_result_type": _type_name_of(result)}, SOURCE_FAILURE_ENVELOPE_MALFORMED


# ---------------------------------------------------------------------------------------------
# Total helpers
# ---------------------------------------------------------------------------------------------


def _is_non_empty_str(value: object) -> bool:
    """`value` is a string with at least one character."""
    return isinstance(value, str) and bool(value)


def _value_is_structural(value: object) -> bool:
    """`value` is a non-empty string whose first and last characters are not whitespace and which
    holds no carriage return, line feed, tab, C0 control character or DEL. The seam module
    restates this predicate; `test_the_structural_predicates_equal_the_contract_pattern` pins both
    to the closed output contract."""
    if not isinstance(value, str) or not value:
        return False
    if value[0].isspace() or value[-1].isspace():
        return False
    return all(
        character not in "\r\n\t" and ord(character) >= 32 and ord(character) != 127
        for character in value
    )


def _records_of(envelope: object) -> tuple:
    """The `records` member of an envelope as a tuple, `()` for any other shape."""
    if not isinstance(envelope, dict):
        return ()
    records = envelope.get("records")
    if not isinstance(records, (tuple, list)):
        return ()
    return tuple(records)


def _declared_items_of(envelope: object) -> tuple[str, ...]:
    """Every declared-unreadable or declared-missing item, as structural strings. A string member
    that is not structural is carried quoted (and quoted again when it is still not structural),
    and a member that is not a string is carried as `<type name>`, rather than dropped: this is a
    disclosure about dropped items, and dropping an entry from it would be the same defect one
    level down. No text of a seam value is rendered through its own methods. Every carried item
    is structural (`test_a_declared_item_that_is_not_structural_is_source_unavailable`,
    `test_a_hostile_declared_item_never_makes_the_acquisition_raise`)."""
    if not isinstance(envelope, dict):
        return ()
    items: list[str] = []
    for key in ("unreadable_items", "missing_paths"):
        value = envelope.get(key)
        if isinstance(value, (tuple, list)):
            items.extend(_carried_item(item) for item in value)
    return tuple(items)


def _carried_item(item: object) -> str:
    """One declared item as a structural string. After the boundary copy an item is a plain value
    or an `_Unrepresentable`; no method of a seam value is called."""
    kind = type(item)
    if issubclass(kind, str):
        text = str.__str__(item)
        if _value_is_structural(text):
            return text
        shown = str.__repr__(text)
        return shown if _value_is_structural(shown) else str.__repr__(shown)
    if kind is _Unrepresentable:
        return "<" + item.type_name + ">"  # type: ignore[attr-defined]
    return "<" + _type_name_of(item) + ">"


def _declared_items_well_formed(envelope: dict) -> bool:
    """A present `missing_paths` or `unreadable_items` is a tuple or list of structural strings."""
    for key in ("unreadable_items", "missing_paths"):
        if key not in envelope:
            continue
        value = envelope[key]
        if not isinstance(value, (tuple, list)):
            return False
        if not all(_value_is_structural(item) for item in value):
            return False
    return True


def _record_ids_of(envelope: object) -> tuple[str, ...]:
    """Every string record id in an envelope's records."""
    return tuple(
        record["evidence_record_id"]
        for record in _records_of(envelope)
        if isinstance(record, dict) and isinstance(record.get("evidence_record_id"), str)
    )


def _shaped(value: object, alphabet: str, minimum: int, maximum: int) -> bool:
    """A string of `minimum` to `maximum` characters, all in `alphabet`."""
    if not isinstance(value, str) or not minimum <= len(value) <= maximum:
        return False
    return all(character in alphabet for character in value)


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


def _record_is_well_formed(record: object) -> bool:
    """The frozen `$defs/evidence_record` constraints, by character loops."""
    if not isinstance(record, dict):
        return False
    if set(record) != set(EVIDENCE_RECORD_REQUIRED_FIELDS):
        return False
    record_id = record["evidence_record_id"]
    if not isinstance(record_id, str) or len(record_id) != 7 or not record_id.startswith("EV-"):
        return False
    if not all(character in _DIGITS for character in record_id[3:]):
        return False
    for field in ("evidence_source_class", "acquisition_method"):
        value = record[field]
        if not _shaped(value, _CODE_ALPHABET, 3, 64) or value[0] not in _UPPER:
            return False
    source = record["source"]
    if not isinstance(source, str) or not 1 <= len(source) <= _SOURCE_MAX_LENGTH:
        return False
    for character in source:
        if character in " \t\r\n" or ord(character) < 32 or ord(character) == 127:
            return False
    if not _timestamp_is_utc_shaped(record["recorded_at_utc"]):
        return False
    return _shaped(
        record["content_sha256"], _HEX_DIGITS, _SHA256_HEX_LENGTH, _SHA256_HEX_LENGTH
    )


# ---------------------------------------------------------------------------------------------
# Run chain predicates. Each is total over the one state dict.
# ---------------------------------------------------------------------------------------------


def _target_resolved(state: dict) -> bool:
    """The target seam answered, reported no refusal, and named a repository and a commit."""
    if state.get("target_failure") is not None:
        return False
    target = state.get("target")
    if not isinstance(target, dict) or target.get("refusal") is not None:
        return False
    return _is_non_empty_str(target.get("repository_name")) and _is_non_empty_str(
        target.get("commit_sha")
    )


def _profile_usable(state: dict) -> bool:
    """The profile answered with a non-empty `controls` list, every member a dict carrying a
    `control_id` and exactly one `evidence_source_classes` member."""
    if state.get("profile_failure") is not None:
        return False
    profile = state.get("profile")
    if not isinstance(profile, dict):
        return False
    controls = profile.get("controls")
    if not isinstance(controls, (tuple, list)) or not controls:
        return False
    for control in controls:
        if not isinstance(control, dict) or not _is_non_empty_str(control.get("control_id")):
            return False
        classes = control.get("evidence_source_classes")
        if not isinstance(classes, (tuple, list)) or len(classes) != 1:
            return False
        if not _is_non_empty_str(classes[0]):
            return False
    return True


def _minimum_counts_usable(state: dict) -> bool:
    """A Mapping whose key set is exactly the six classes, every value an int (never a bool) of
    at least one."""
    counts = state.get("minimum_counts")
    if not isinstance(counts, Mapping):
        return False
    if set(counts) != set(SIX_EVIDENCE_SOURCE_CLASSES):
        return False
    for value in counts.values():
        if isinstance(value, bool) or not isinstance(value, int) or value < 1:
            return False
    return True


# ---------------------------------------------------------------------------------------------
# Class chain predicates. Each is total over one class's state dict.
# ---------------------------------------------------------------------------------------------


def _class_seam_answered(state: dict) -> bool:
    """The seam did not raise, answered a mapping, reported no read error, and carried a
    well-formed envelope (D35-10)."""
    if state.get("failure") is not None:
        return False
    envelope = state.get("envelope")
    if not isinstance(envelope, dict):
        return False
    if envelope.get("read_error") is not None:
        return False
    if not isinstance(envelope.get("records"), (tuple, list)):
        return False
    return _declared_items_well_formed(envelope)


def _class_seam_refused_nothing(state: dict) -> bool:
    """The envelope's own `refused` is absent or `None`, and its `refusal_reasons` are absent or
    empty, so a seam that lists reasons without a refusal reads as refused and never as missing.
    Fails closed on a non-dict envelope. Enforced by
    `test_refusal_reasons_without_a_refusal_are_refused`."""
    envelope = state.get("envelope")
    if not isinstance(envelope, dict) or envelope.get("refused") is not None:
        return False
    return _refusal_reasons_are_empty(envelope)


def _refusal_reasons_are_empty(envelope: dict) -> bool:
    """The `refusal_reasons` key is absent, or a tuple or list of length zero. `None` or a string
    fails closed."""
    if "refusal_reasons" not in envelope:
        return True
    reasons = envelope["refusal_reasons"]
    return isinstance(reasons, (tuple, list)) and len(reasons) == 0


def _every_class_record_is_fixture_marked(state: dict) -> bool:
    """Every record's `source` is a string starting `fixture:` with a character after it."""
    for record in _records_of(state.get("envelope")):
        if not isinstance(record, dict):
            return False
        source = record.get("source")
        if not isinstance(source, str) or not source.startswith(FIXTURE_SOURCE_PREFIX):
            return False
        if len(source) <= len(FIXTURE_SOURCE_PREFIX):
            return False
    return True


def _every_class_record_is_well_formed(state: dict) -> bool:
    """Every record satisfies the frozen `$defs/evidence_record` constraints."""
    return all(_record_is_well_formed(record) for record in _records_of(state.get("envelope")))


def _every_class_record_carries_this_class(state: dict) -> bool:
    """Every record is stamped with the class whose seam returned it (D35-11). Fails closed."""
    wanted = state.get("evidence_source_class")
    for record in _records_of(state.get("envelope")):
        if not isinstance(record, dict) or record.get("evidence_source_class") != wanted:
            return False
    return True


def _every_class_record_id_is_unique(state: dict) -> bool:
    """No record id repeats within the class or against the record ids in `other_record_ids`,
    which `_walk_classes` fills with the ids of the other classes that keep their records."""
    if not _record_ids_are_unique_within(state):
        return False
    identifiers = _record_ids_of(state.get("envelope"))
    return not (set(identifiers) & set(state.get("other_record_ids", ())))


def _record_ids_are_unique_within(state: dict) -> bool:
    """Every record is a dict, every record id a string, and no id repeats inside this class. This
    is the intra-class half of uniqueness; `_walk_classes` calls it in pass A so that a class whose
    own records repeat an id is not a keeper and its ids never reach another class (CR35R2-W1).
    Enforced by `test_an_internal_duplicate_never_refuses_another_class` and
    `test_each_35_08_condition_is_load_bearing`."""
    records = _records_of(state.get("envelope"))
    identifiers = [
        record.get("evidence_record_id") for record in records if isinstance(record, dict)
    ]
    if len(identifiers) != len(records):
        return False
    if not all(isinstance(identifier, str) for identifier in identifiers):
        return False
    return len(identifiers) == len(set(identifiers))


def _provenance_is_sound(provenance: object) -> bool:
    if not isinstance(provenance, dict):
        return False
    if set(provenance) != set(SUPPLIED_PROVENANCE_FIELDS):
        return False
    if not all(_value_is_structural(provenance[field]) for field in SUPPLIED_PROVENANCE_FIELDS):
        return False
    return provenance["issuer"] in SUPPLIED_ISSUERS


def _provenance_is_absent_or_sound(provenance: object) -> bool:
    """`None`, or a sound provenance block: an empty class carries no junk provenance."""
    return provenance is None or _provenance_is_sound(provenance)


def _disclosure_is_sound(disclosure: object) -> bool:
    if not isinstance(disclosure, dict):
        return False
    wanted = set(_DISCLOSURE_VALUE_FIELDS) | {"evidence_authority_agreement", "premise_codes"}
    if set(disclosure) != wanted:
        return False
    if not all(isinstance(disclosure[field], str) for field in _DISCLOSURE_VALUE_FIELDS):
        return False
    if disclosure["evidence_authority_agreement"] not in (AGREE, DISAGREE):
        return False
    codes = disclosure["premise_codes"]
    if not (isinstance(codes, (tuple, list)) and all(isinstance(code, str) for code in codes)):
        return False
    return (
        _disclosure_values_are_in_contract(disclosure)
        and _premise_codes_are_codes(codes)
        and _agreement_matches_the_values(disclosure)
    )


def _disclosure_values_are_in_contract(disclosure: dict) -> bool:
    """The four disclosure values are structural strings within the contract caps: 23 characters
    for the two authorities, 12 for the two scopes (CR35-03). Enforced by
    `test_a_disclosure_value_outside_the_contract_is_refused`."""
    for field in _DISCLOSURE_VALUE_FIELDS:
        value = disclosure.get(field)
        if not _value_is_structural(value):
            return False
        cap = _SCOPE_VALUE_MAX_LENGTH if field.endswith("scope") else _AUTHORITY_VALUE_MAX_LENGTH
        if len(value) > cap:
            return False
    return True


def _premise_codes_are_codes(codes: object) -> bool:
    """Every premise code is a string of the code alphabet starting with an upper-case letter
    (CR35-03). Enforced by `test_a_premise_code_outside_the_code_shape_is_refused`."""
    if not isinstance(codes, (tuple, list)):
        return False
    for code in codes:
        if not _shaped(code, _CODE_ALPHABET, 1, 10_000) or code[0] not in _UPPER:
            return False
    return True


def _agreement_matches_the_values(disclosure: dict) -> bool:
    """`evidence_authority_agreement` is the one the four values recompute to: `AGREE` exactly
    when both pairs are equal (CR35-04). Enforced by
    `test_an_agreement_that_contradicts_its_values_is_refused`."""
    pairs_equal = disclosure.get("catalog_evidence_authority") == disclosure.get(
        "scope_registry_evidence_authority"
    ) and disclosure.get("catalog_scope") == disclosure.get("scope_registry_scope")
    wanted = AGREE if pairs_equal else DISAGREE
    return disclosure.get("evidence_authority_agreement") == wanted


def _slot_is_the_design_slot(envelope: dict, evidence_source_class: str) -> bool:
    """The envelope's slot id is the class's one design-record slot (CR35-01). Enforced by
    `test_a_slot_other_than_the_design_slot_is_refused`."""
    slot_id = envelope.get("slot_id")
    return isinstance(slot_id, str) and slot_id == SUPPLIED_SLOT_ID_BY_CLASS.get(
        evidence_source_class
    )


def _envelope_is_the_supplied_form(envelope: dict) -> bool:
    """The envelope's `acquisition_form` is the DESIGN-03 ruled form (CR35-07). Enforced by
    `test_an_envelope_that_is_not_the_supplied_form_is_refused`."""
    return envelope.get("acquisition_form") == SUPPLIED_ARTIFACT_FORM


def _envelope_names_its_own_class(envelope: dict, evidence_source_class: str) -> bool:
    """The envelope's own `evidence_source_class` is the class whose seam answered (CR35-07)."""
    return envelope.get("evidence_source_class") == evidence_source_class


def _supplied_metadata_is_well_formed(state: dict) -> bool:
    """A supplied class carries its design slot, the supplied form, its own class, a sound
    disclosure and a sound provenance block (when it holds records) or none-or-sound provenance
    (when it does not). The repository and platform classes carry none of the three."""
    envelope = state.get("envelope")
    if not isinstance(envelope, dict):
        return False
    if state.get("evidence_source_class") in SUPPLIED_EVIDENCE_SOURCE_CLASSES:
        if not _slot_is_the_design_slot(envelope, state["evidence_source_class"]):
            return False
        if not _envelope_is_the_supplied_form(envelope):
            return False
        if not _envelope_names_its_own_class(envelope, state["evidence_source_class"]):
            return False
        if not _disclosure_is_sound(envelope.get("disclosure")):
            return False
        if _records_of(envelope):
            return _provenance_is_sound(envelope.get("provenance"))
        return _provenance_is_absent_or_sound(envelope.get("provenance"))
    return all(envelope.get(key) is None for key in ("slot_id", "provenance", "disclosure"))


def _class_commit_binding_holds(state: dict) -> bool:
    """D24-10, kept: the repository class's envelope reports the commit the target names. True for
    every other class."""
    if state.get("evidence_source_class") != REPOSITORY_EVIDENCE_SOURCE_CLASS:
        return True
    envelope = state.get("envelope")
    reported = envelope.get("commit_sha") if isinstance(envelope, dict) else None
    contracted = state.get("contracted_commit")
    if not _is_non_empty_str(reported) or not _is_non_empty_str(contracted):
        return False
    return reported == contracted


def _class_acquisition_is_complete(state: dict) -> bool:
    """No declared unreadable or missing item, and no shortfall against the minimum count.

    A deliberate divergence from D24-09: a partial gap here is `ACQUISITION_INCOMPLETE`, not a
    disclosure only (D35-10)."""
    envelope = state.get("envelope")
    if _declared_items_of(envelope):
        return False
    records = _records_of(envelope)
    minimum = state.get("minimum_count")
    return not (records and isinstance(minimum, int) and len(records) < minimum)


def _class_has_records(state: dict) -> bool:
    """The class holds at least one record."""
    return bool(_records_of(state.get("envelope")))


# ---------------------------------------------------------------------------------------------
# Assembly
# ---------------------------------------------------------------------------------------------


def _walk(
    chain: tuple[tuple[str, str], ...], state: dict
) -> tuple[tuple[dict, ...], str | None, tuple]:
    """Walk `chain` through `globals()`, so a rebinding of a predicate is observed at call time.
    Returns the checks, the first failing code and every failing code."""
    namespace = globals()
    checks: list[dict] = []
    primary: str | None = None
    for code, predicate in chain:
        answer = bool(namespace[predicate](state))
        checks.append({"code": code, "predicate": predicate, "answer": answer})
        if not answer and primary is None:
            primary = code
    reasons = tuple(entry["code"] for entry in checks if not entry["answer"])
    return tuple(checks), primary, reasons


def _keeps_records_apart_from_uniqueness(first_failing: str | None) -> bool:
    """A class keeps its records when no check other than cross-class uniqueness failed (an
    intra-class repeat is judged in pass A), or the first one that failed is a record-keeping
    status (R35-G2). Enforced by
    `test_a_class_that_drops_its_records_never_refuses_another_by_record_id`."""
    return first_failing is None or first_failing in _RECORD_KEEPING_STATUSES


def _walk_classes(
    states: dict[str, dict],
) -> dict[str, tuple[tuple[dict, ...], str | None, tuple]]:
    """Walk the class chain over every class in two passes, through `globals()` (R35-G2).

    Pass A calls every predicate but uniqueness, once per class, in class order, and judges
    intra-class uniqueness through `_record_ids_are_unique_within` (CR35R2-W1): a repeat inside
    one class sets that class's first failing code to the uniqueness code, so it is not a keeper.
    A class keeps its records when its first failing pass-A code is `None` or a record-keeping
    status. Pass B calls
    the uniqueness predicate once per class over a state that names only the record ids of the
    other classes that keep their records, so a class that dropped its records can never change
    another class's status (D35-09, D35-11). The checks are assembled in chain order, so the
    primary reason stays the first failing position of the chain. Returns, per class, the checks,
    the first failing code and every failing code."""
    namespace = globals()
    answers: dict[str, dict[str, bool]] = {}
    keeping: dict[str, bool] = {}
    for name, state in states.items():
        answers[name] = {}
        first_failing: str | None = None
        for code, predicate in _CLASS_CHECKS:
            if code == EVIDENCE_RECORD_ID_NOT_UNIQUE:
                if not _record_ids_are_unique_within(state) and first_failing is None:
                    first_failing = code
                continue
            answers[name][code] = bool(namespace[predicate](state))
            if not answers[name][code] and first_failing is None:
                first_failing = code
        keeping[name] = bool(_keeps_records_apart_from_uniqueness(first_failing))
    walked: dict[str, tuple[tuple[dict, ...], str | None, tuple]] = {}
    for name, state in states.items():
        other_ids = tuple(
            identifier
            for other, other_state in states.items()
            if other != name and keeping[other]
            for identifier in _record_ids_of(other_state.get("envelope"))
        )
        for code, predicate in _CLASS_CHECKS:
            if code == EVIDENCE_RECORD_ID_NOT_UNIQUE:
                answers[name][code] = bool(
                    namespace[predicate](dict(state, other_record_ids=other_ids))
                )
        checks = tuple(
            {"code": code, "predicate": predicate, "answer": answers[name][code]}
            for code, predicate in _CLASS_CHECKS
        )
        reasons = tuple(entry["code"] for entry in checks if not entry["answer"])
        walked[name] = (checks, reasons[0] if reasons else None, reasons)
    return walked


def _seam_refusal_of(envelope: object) -> str | None:
    """The envelope's own `refused`, when it is a code; a marker for any other non-None value."""
    if not isinstance(envelope, dict):
        return None
    refused = envelope.get("refused")
    if refused is None:
        return None
    if _shaped(refused, _CODE_ALPHABET, 1, 10_000) and refused[0] in _UPPER:
        return refused
    return SEAM_REFUSAL_NOT_A_CODE


def _source_failure_of(state: dict, answered: bool) -> str | None:
    """Why a class's source was unavailable, or `None` when it answered."""
    if answered:
        return None
    if state.get("failure") is not None:
        return state["failure"]
    envelope = state.get("envelope")
    if isinstance(envelope, dict) and envelope.get("read_error") is not None:
        return SOURCE_FAILURE_READ_ERROR
    return SOURCE_FAILURE_ENVELOPE_MALFORMED


def _not_walked(evidence_source_class: str) -> dict:
    return {
        "evidence_source_class": evidence_source_class,
        "status": CLASS_NOT_WALKED_RUN_REFUSED,
        "primary_reason": None,
        "reasons": (),
        "checks": (),
        "records": (),
        "observations": (),
        "unreadable_items": (),
        "source_failure": None,
        "seam_refusal": None,
        "slot_id": None,
        "provenance": None,
        "disclosure": None,
        "minimum_count": None,
    }


def _class_entry(state: dict, walked: tuple[tuple[dict, ...], str | None, tuple]) -> dict:
    checks, primary, reasons = walked
    status = primary if primary is not None else ACQUIRED
    envelope = state["envelope"]
    answered = checks[0]["answer"]
    metadata_ok = checks[6]["answer"]
    kept = ()
    if status in _RECORD_KEEPING_STATUSES:
        kept = tuple(
            {field: record[field] for field in EVIDENCE_RECORD_REQUIRED_FIELDS}
            for record in _records_of(envelope)
        )
    observations = tuple(
        {
            "evidence_record_id": record["evidence_record_id"],
            "content_sha256": record["content_sha256"],
            "observation_kind": OBSERVATION_KIND_OPAQUE_DIGEST_REFERENCE,
        }
        for record in kept
    )
    carried = isinstance(envelope, dict) and metadata_ok
    provenance = envelope.get("provenance") if carried else None
    disclosure = envelope.get("disclosure") if carried else None
    return {
        "evidence_source_class": state["evidence_source_class"],
        "status": status,
        "primary_reason": primary,
        "reasons": reasons,
        "checks": checks,
        "records": kept,
        "observations": observations,
        "unreadable_items": _declared_items_of(envelope),
        "source_failure": _source_failure_of(state, answered),
        "seam_refusal": _seam_refusal_of(envelope),
        "slot_id": envelope.get("slot_id") if carried else None,
        "provenance": dict(provenance) if isinstance(provenance, dict) else None,
        "disclosure": dict(disclosure) if isinstance(disclosure, dict) else None,
        "minimum_count": state["minimum_count"],
    }


def acquire_six_class_evidence(
    *,
    profile_provider: ProfileProvider,
    target_provider: TargetProvider,
    repository_evidence_provider: RepositoryEvidenceProvider,
    platform_evidence_provider: PlatformEvidenceProvider,
    service_evidence_provider: SuppliedEvidenceProvider,
    organizational_evidence_provider: SuppliedEvidenceProvider,
    application_evidence_provider: SuppliedEvidenceProvider,
    ems_evidence_provider: SuppliedEvidenceProvider,
    minimum_counts: Mapping[str, int],
) -> dict:
    """This module's single entry point. Keyword-only, eight zero-argument seams, one dict return,
    and never a raise, for any seam answer (each is copied at `_call_seam`). `minimum_counts` is
    the caller's own `Mapping` and is checked by `_minimum_counts_usable`.

    Each seam is called exactly once, in the order of the parameters, before any check. The run
    chain is walked first; when it refuses, every class is `CLASS_NOT_WALKED_RUN_REFUSED`.
    Otherwise the class chain is walked once per class over that class's own state, so one class
    failing never changes another's status. `records` and `observations` are non-empty only for
    `ACQUIRED` and `ACQUISITION_INCOMPLETE`.
    """
    profile, profile_failure = _call_seam(profile_provider)
    target, target_failure = _call_seam(target_provider)
    envelopes: dict[str, tuple[object, str | None]] = {}
    seams = (
        repository_evidence_provider,
        platform_evidence_provider,
        service_evidence_provider,
        organizational_evidence_provider,
        application_evidence_provider,
        ems_evidence_provider,
    )
    for evidence_source_class, seam in zip(SIX_EVIDENCE_SOURCE_CLASSES, seams):
        envelopes[evidence_source_class] = _call_seam(seam)

    run_state = {
        "profile": profile,
        "profile_failure": profile_failure,
        "target": target,
        "target_failure": target_failure,
        "minimum_counts": minimum_counts,
    }
    run_checks, run_primary, run_reasons = _walk(_RUN_CHECKS, run_state)
    run = {
        "state": RUN_REFUSED if run_primary is not None else RUN_ACCEPTED,
        "primary_reason": run_primary,
        "reasons": run_reasons,
        "checks": run_checks,
    }

    classes: dict[str, dict] = {}
    if run_primary is not None:
        for evidence_source_class in SIX_EVIDENCE_SOURCE_CLASSES:
            classes[evidence_source_class] = _not_walked(evidence_source_class)
    else:
        states: dict[str, dict] = {}
        for evidence_source_class in SIX_EVIDENCE_SOURCE_CLASSES:
            envelope, failure = envelopes[evidence_source_class]
            states[evidence_source_class] = {
                "evidence_source_class": evidence_source_class,
                "envelope": envelope,
                "failure": failure,
                "contracted_commit": target.get("commit_sha") if isinstance(target, dict) else None,
                "minimum_count": minimum_counts[evidence_source_class],
            }
        walked = _walk_classes(states)
        for evidence_source_class in SIX_EVIDENCE_SOURCE_CLASSES:
            classes[evidence_source_class] = _class_entry(
                states[evidence_source_class], walked[evidence_source_class]
            )

    return {
        "module": MODULE_NAME,
        "schema_version": SCHEMA_VERSION,
        "mode": MODE,
        "run": run,
        "classes": classes,
    }


def observation_binding_problems(result: object) -> list[str]:
    """`[]` only when every class's observations correspond one to one, in order, to its records
    (same id, same `content_sha256`, the one kind) and no record id repeats across classes.
    Total over any input."""
    if not isinstance(result, dict) or not isinstance(result.get("classes"), dict):
        return ["result is not a mapping with a classes mapping"]
    problems: list[str] = []
    seen: list[object] = []
    for name, entry in result["classes"].items():
        if not isinstance(entry, dict):
            problems.append(f"{name}: entry is not a mapping")
            continue
        records = entry.get("records")
        observations = entry.get("observations")
        if not isinstance(records, (tuple, list)) or not isinstance(observations, (tuple, list)):
            problems.append(f"{name}: records or observations are not sequences")
            continue
        if len(records) != len(observations):
            problems.append(f"{name}: {len(records)} records but {len(observations)} observations")
            continue
        for record, observation in zip(records, observations):
            if not isinstance(record, dict) or not isinstance(observation, dict):
                problems.append(f"{name}: a record or observation is not a mapping")
                continue
            seen.append(record.get("evidence_record_id"))
            if (
                observation.get("evidence_record_id") != record.get("evidence_record_id")
                or observation.get("content_sha256") != record.get("content_sha256")
                or observation.get("observation_kind") != OBSERVATION_KIND_OPAQUE_DIGEST_REFERENCE
            ):
                problems.append(f"{name}: an observation does not bind its record")
    keyed = [identifier for identifier in seen if isinstance(identifier, str)]
    if len(keyed) != len(set(keyed)):
        problems.append("a record id repeats across classes")
    return problems
