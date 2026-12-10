"""The run label, each control's evidence origin and the placeholder labels (DEMO-5, Phase 76).

D5LABEL-01 (D76-09..13): `run_label` derives one of three ruled cases from the run manifest's
`retained_set_sha256` and a consumption record matched on `run_id` and `manifest_sha256`, and
from nothing else: it takes no package and no terminal record, so the package's fixture text
cannot decide it. The three texts are the developer's wording ruling (76-DISCUSSION-LOG.md,
D76-11..13), carried verbatim; any change to them goes back to the developer (D76-14). Case c's
fields all come from the consumption record (D76-13).

R76-P2, selected "Literal D76-10 + refuse contradiction (Recommended)": an absent, ill-formed or
non-matching consumption record gives case b and the label still renders (D76-10, D76-12); no
refusal exists for an ill-formed record. The one refusal, `LABEL_CONSUMPTION_TARGET_DIFFERS`, is a
well-formed record that matches `run_id` and `manifest_sha256` but names a target repository or
commit other than the manifest's, so case c never states a target the run did not have. The
checks run in this order (agent pick (not a ruling)): well-formedness, then the match, then the
contradiction.

G76-04, selected "Tighten: kind, version, id pattern (Recommended)" (76-GAP-RULINGS.md, amending
R76-P2's well-formedness): a record whose record_kind or schema_version differs from the committed
v6.7 record's (`CONSUMPTION_RECORD_KIND`, `CONSUMPTION_SCHEMA_VERSION`), or whose authorization_id
does not fully match `run_service_request.AUTHORIZATION_ID_PATTERN` (imported, not retyped) or
contains the word D76-13 bans, in any case, is ill-formed, so case b; no refusal is added. So case
c never carries a newline, Markdown or that word from a record the run service never wrote
(D76-13). Agent picks (not rulings): the accepted kind and version are constants here, pinned to
the committed record by a test, because code never reads `.planning/` (D76-06); the word check is
the same predicate as `test_no_label_uses_the_word_live` (a word-boundary match, any case).

D5LABEL-02 (D76-04, D76-17): `evidence_origins` labels each control target-fetched, synthetic
fixture, supplied placeholder or mixed, from the package's cited records and the fixture manifest
the run binds by `fixture_corpus_sha256` (agent pick (not a ruling): the fixture manifest is an
input, refused unless its canonical digest is the bound one). A control citing no record is
refused; no default origin exists (D76-04). The slots are `run_service_retained.WORKFLOW_SLOTS`,
imported, not retyped.

G76-01, selected "Per record, by digest (Recommended)" (76-GAP-RULINGS.md, amending D76-17):
evidence origin is decided per record, by digest. A cited record counts as fetched only if its
cited `content_sha256` differs from the base fixture record's digest (sha256 of its `content_text`,
UTF-8), that is, the retained set actually replaced it; this holds with or without the retained
set supplied, so a partial set (one serving S039 alone) labels only the records it replaced.

R76-P3, selected "Keep deviation + contrast test (Recommended)", is kept beside G76-01 (agent pick
(not a ruling)): a cited record counts as fetched only when all three hold, `retained_set_sha256`
non-null (R76-P3: when it is null no target material was retained, D45-04), its record's slot in
`run_service_retained.WORKFLOW_SLOTS` (D76-17), and its cited digest differing from the base
record's (G76-01). The ruling states a necessary condition; keeping the other two is stricter. A
differing digest on an entry that is not fetched, whose record has a base record, is refused
`ORIGIN_RECORD_UNKNOWN` (GI-05, D81-02). This supersedes R76-P3's "no refusal" for that case, by
developer ruling R81-P2, "Refuse; amend the leg (Recommended)". Supplied entries and the retained
set's own derivation are not compared (agent pick (not a ruling)). The decision is per cited
entry, on that entry's own digest, so two citations of one record are never merged (agent pick
(not a ruling)). `content_digest` is the one content digest formula (D81-08).

GR76-01, selected "Fix in a gap plan (Recommended)" (76-REVIEW-GAPS-RULINGS.md): a cited
`content_sha256` that is not a 64-character lowercase hex string, or is absent, is refused
`ORIGIN_RECORD_UNKNOWN` before any digest comparison, so no such value can read as replaced.
Agent pick (not a ruling): the check runs on every cited entry and on every path, including where
no comparison would run (a null `retained_set_sha256`, a non-workflow slot, the retained set's own
derivation). It checks shape only, never whether a well-formed digest is the expected one.

D5TRACE-02 needs each cited record's own origin. Agent pick (not a ruling): `cited_record_origins`
exposes it here, over the same `_cited_kind` rule, each record's label passed through
`_origin_of`, so the renderer never re-derives it (Phase 77, plan 77-03).

When the retained set is supplied (D76-17), its index and materialised manifest must be bound to
the run, and the origins they imply must agree with the ones derived from the package's records,
or the derivation is refused (`ORIGIN_RETAINED_DISAGREES`).

IN-01 (D81-02, Phase 81, plan 81-02): the index is also bound by its materialised-manifest digest;
an index whose `materialised_manifest_sha256` is absent or is not the canonical digest of the
materialised manifest given with it is refused `ORIGIN_RETAINED_NOT_BOUND`. IN-05/GI-06: control
ids are read whole, `[0-9]` digits between word boundaries, so a longer number or a following
digit of another script never names a shorter id.

D5LABEL-03: `placeholder_controls` and `placeholder_label_problems` cross-check the supplied
placeholders against the terminal record's synthetic-controls label.

It reads only its arguments: no file, no clock, no environment, no network, and it writes nothing.
"""

from __future__ import annotations

import hashlib
import re
from typing import Final

import hayes_verify.demo3_fixture_run as fixture_run
from hayes_verify import run_service_request as request_contract
from hayes_verify import run_service_retained as retained

# The ruled run-label texts, verbatim (76-DISCUSSION-LOG.md, D76-11, D76-12, D76-13).
RUN_LABEL_FIXTURE: Final[str] = "Fixture run: no material was retained from the target"
RUN_LABEL_UNMATCHED: Final[str] = "Retained replay, not matched to an authorized run"
RUN_LABEL_AUTHORIZED: Final[str] = "Authorized run under {authorization}, target {repository}@{sha}"

RUN_CASE_FIXTURE: Final[str] = "fixture"
RUN_CASE_UNMATCHED: Final[str] = "unmatched"
RUN_CASE_AUTHORIZED: Final[str] = "authorized"

# The four ruled C7 origin labels (SEMANTICS_TABLE.json rows R038-R041).
ORIGIN_TARGET: Final[str] = "target-fetched"
ORIGIN_SYNTHETIC: Final[str] = "synthetic fixture"
ORIGIN_PLACEHOLDER: Final[str] = "supplied placeholder"
ORIGIN_MIXED: Final[str] = "mixed"

SYNTHETIC_SOURCE_PREFIX: Final[str] = "fixture:synthetic/"
SYNTHETIC_ISSUER: Final[str] = "FIXTURE_SYNTHETIC"

CONSUMPTION_KEYS: Final[frozenset[str]] = frozenset(
    {
        "authorization_id",
        "commit_sha",
        "manifest_sha256",
        "record_kind",
        "run_id",
        "schema_version",
        "target_repository",
    }
)
# G76-04: the committed v6.7 consumption record's measured record_kind and schema_version (code
# never reads .planning/, D76-06, and no src constant holds the kind); pinned to the committed
# record by tests/test_demo5_labels.py::
# test_the_accepted_kind_and_version_are_the_committed_records.
CONSUMPTION_RECORD_KIND: Final[str] = "V67_RISKMVP_CONSUMPTION"
CONSUMPTION_SCHEMA_VERSION: Final[int] = 1
_TEXT_KEYS: Final[tuple[str, ...]] = (
    "authorization_id",
    "commit_sha",
    "manifest_sha256",
    "record_kind",
    "run_id",
    "target_repository",
)

LABEL_CONSUMPTION_TARGET_DIFFERS: Final[str] = "LABEL_CONSUMPTION_TARGET_DIFFERS"
ORIGIN_NO_EVIDENCE_CITED: Final[str] = "ORIGIN_NO_EVIDENCE_CITED"
ORIGIN_RECORD_UNKNOWN: Final[str] = "ORIGIN_RECORD_UNKNOWN"
ORIGIN_SOURCE_NOT_SYNTHETIC: Final[str] = "ORIGIN_SOURCE_NOT_SYNTHETIC"
ORIGIN_FIXTURE_NOT_BOUND: Final[str] = "ORIGIN_FIXTURE_NOT_BOUND"
ORIGIN_RETAINED_WITHOUT_DIGEST: Final[str] = "ORIGIN_RETAINED_WITHOUT_DIGEST"
ORIGIN_RETAINED_NOT_BOUND: Final[str] = "ORIGIN_RETAINED_NOT_BOUND"
ORIGIN_RETAINED_DISAGREES: Final[str] = "ORIGIN_RETAINED_DISAGREES"

_CONTROL_ID_PATTERN: Final[str] = r"\bEMS-CTRL-[0-9]{3}\b"
_SHA256_HEX_PATTERN: Final[str] = r"[0-9a-f]{64}"


class LabelRefused(ValueError):
    """A refused label or origin. `code` names the rule; the message never carries a path."""

    def __init__(self, code: str, detail: str) -> None:
        super().__init__(f"{code}: {detail}")
        self.code = code


def _kind_and_version_match(consumption: dict) -> bool:
    """G76-04: the record_kind and schema_version of the committed v6.7 record."""
    version = consumption["schema_version"]
    return (
        consumption["record_kind"] == CONSUMPTION_RECORD_KIND
        and isinstance(version, int)
        and not isinstance(version, bool)
        and version == CONSUMPTION_SCHEMA_VERSION
    )


def _authorization_id_well_formed(text: str) -> bool:
    """G76-04: the run service's authorization-id pattern, whole, without the D76-13 word."""
    return (
        re.fullmatch(request_contract.AUTHORIZATION_ID_PATTERN, text) is not None
        and re.search(r"\blive\b", text, re.IGNORECASE) is None
    )


def _well_formed(consumption: object) -> bool:
    if not isinstance(consumption, dict) or set(consumption) != CONSUMPTION_KEYS:
        return False
    if not all(isinstance(consumption[key], str) for key in _TEXT_KEYS):
        return False
    version = consumption["schema_version"]
    if not isinstance(version, int) or isinstance(version, bool):
        return False
    # Each called by its module-global name at call time, so an in-memory disarm reaches it.
    if not _kind_and_version_match(consumption):
        return False
    return _authorization_id_well_formed(consumption["authorization_id"])


def run_label(manifest: dict, manifest_sha256: str, consumption: dict | None) -> dict:
    """The run-level label of one run (D76-09..13, R76-P2)."""
    label: dict = {
        "case": RUN_CASE_FIXTURE,
        "text": RUN_LABEL_FIXTURE,
        "authorization_id": None,
        "target_repository": None,
        "commit_sha": None,
    }
    if manifest["retained_set_sha256"] is None:
        return label
    label["case"] = RUN_CASE_UNMATCHED
    label["text"] = RUN_LABEL_UNMATCHED
    if consumption is None or not _well_formed(consumption):
        return label
    if (
        consumption["run_id"] != manifest["run_id"]
        or consumption["manifest_sha256"] != manifest_sha256
    ):
        return label
    if (
        consumption["target_repository"] != manifest["target_repository"]
        or consumption["commit_sha"] != manifest["commit_sha"]
    ):
        raise LabelRefused(
            LABEL_CONSUMPTION_TARGET_DIFFERS,
            "the matching record names a target other than the run manifest's",
        )
    label["case"] = RUN_CASE_AUTHORIZED
    label["text"] = RUN_LABEL_AUTHORIZED.format(
        authorization=consumption["authorization_id"],
        repository=consumption["target_repository"],
        sha=consumption["commit_sha"],
    )
    label["authorization_id"] = consumption["authorization_id"]
    label["target_repository"] = consumption["target_repository"]
    label["commit_sha"] = consumption["commit_sha"]
    return label


def placeholder_controls(fixture_manifest: dict) -> tuple[str, ...]:
    """The sorted control ids of the supplied entries issued as synthetic placeholders."""
    return tuple(
        sorted(
            entry["control_id"]
            for entry in fixture_manifest["supplied"]
            if entry.get("provenance", {}).get("issuer") == SYNTHETIC_ISSUER
        )
    )


def placeholder_label_problems(
    placeholders: tuple[str, ...] | list[str], synthetic_controls_label: str
) -> list[str]:
    """Every difference between the placeholders and the control ids the label names."""
    named = set(re.findall(_CONTROL_ID_PATTERN, synthetic_controls_label))
    expected = set(placeholders)
    problems = [f"label omits placeholder {control}" for control in sorted(expected - named)]
    problems.extend(
        f"label names non-placeholder {control}" for control in sorted(named - expected)
    )
    return problems


def placeholders_the_label_omits(
    placeholders: tuple[str, ...] | list[str], synthetic_controls_label: str
) -> list[str]:
    """The sorted placeholder ids the label does not name (G76-03, 76-09 option-b)."""
    named = set(re.findall(_CONTROL_ID_PATTERN, synthetic_controls_label))
    return sorted(set(placeholders) - named)


def fixture_manifest_bound(manifest: dict, fixture_manifest: dict) -> bool:
    """True exactly when the fixture manifest is the corpus the run binds by digest."""
    return fixture_run.fixture_corpus_sha256(fixture_manifest) == manifest["fixture_corpus_sha256"]


def _origin_of(kinds: list[str]) -> str:
    """`kinds` holds "placeholder", "fetched" or "synthetic" for each cited record."""
    if all(kind == "placeholder" for kind in kinds):
        return ORIGIN_PLACEHOLDER
    fetched = sum(1 for kind in kinds if kind == "fetched")
    if fetched == len(kinds):
        return ORIGIN_TARGET
    if fetched:
        return ORIGIN_MIXED
    return ORIGIN_SYNTHETIC


def _cited_ids(control: dict) -> list[str]:
    cited = [record["evidence_record_id"] for record in control["cited_records"]]
    if not cited:
        raise LabelRefused(
            ORIGIN_NO_EVIDENCE_CITED, f"control {control['control_id']} cites no record"
        )
    return cited


def _supplied_kinds(fixture_manifest: dict) -> dict[str, str]:
    return {
        entry["evidence_record_id"]: (
            "placeholder"
            if entry.get("provenance", {}).get("issuer") == SYNTHETIC_ISSUER
            else "synthetic"
        )
        for entry in fixture_manifest["supplied"]
    }


def _record_kinds(fixture_manifest: dict, fetched_allowed: bool) -> dict[str, str]:
    kinds: dict[str, str] = {}
    workflow = set(retained.WORKFLOW_SLOTS)
    for record in fixture_manifest["records"]:
        record_id = record["evidence_record_id"]
        if not str(record["source"]).startswith(SYNTHETIC_SOURCE_PREFIX):
            raise LabelRefused(
                ORIGIN_SOURCE_NOT_SYNTHETIC, f"record {record_id} source is not synthetic"
            )
        fetched = fetched_allowed and record["slot_id"] in workflow
        kinds[record_id] = "fetched" if fetched else "synthetic"
    return kinds


def _materialised_kinds(materialised: dict) -> dict[str, str]:
    kinds: dict[str, str] = {}
    for record in materialised["records"]:
        record_id = record["evidence_record_id"]
        source = str(record["source"])
        if source.startswith(retained.RETAINED_SOURCE_PREFIX):
            kinds[record_id] = "fetched"
        elif source.startswith(SYNTHETIC_SOURCE_PREFIX):
            kinds[record_id] = "synthetic"
        else:
            raise LabelRefused(
                ORIGIN_SOURCE_NOT_SYNTHETIC,
                f"materialised record {record_id} source is neither retained nor synthetic",
            )
    return kinds


def content_digest(record: dict) -> str:
    """The one content digest formula: sha256 of the record's `content_text`, UTF-8 (D81-08).

    CR77-IN-02 consumes it from the report module (plan 81-03), so the two cannot disagree.
    """
    return hashlib.sha256(record["content_text"].encode("utf-8")).hexdigest()


def _replaced_by_retained_set(record: dict, cited_sha256: str) -> bool:
    """G76-01: True exactly when the cited digest is not the base record's content digest."""
    return cited_sha256 != content_digest(record)


def _non_fetched_digest_differs(record: dict | None, cited_sha256: str) -> bool:
    """GI-05: True exactly when a base record exists and its content digest is not the cited."""
    return record is not None and content_digest(record) != cited_sha256


def _cited_digest_well_formed(value: object) -> bool:
    """GR76-01: True exactly for a 64-character lowercase hex sha256 and nothing else."""
    return isinstance(value, str) and re.fullmatch(_SHA256_HEX_PATTERN, value) is not None


def _cited_kind(entry: dict, kinds: dict[str, str], base_records: dict[str, dict] | None) -> str:
    """One cited entry's kind; a "fetched" slot counts only if its own digest was replaced."""
    cited = entry.get("content_sha256")
    # GR76-01: called by its module-global name at call time, so an in-memory disarm reaches it;
    # it runs on every cited entry on every path, before any digest comparison.
    if not _cited_digest_well_formed(cited):
        raise LabelRefused(
            ORIGIN_RECORD_UNKNOWN,
            f"record {entry['evidence_record_id']} cites no well-formed content digest",
        )
    kind = kinds[entry["evidence_record_id"]]
    if kind != "fetched":
        # GI-05 (D81-02, R81-P2): called by its module-global name at call time, so an in-memory
        # disarm reaches it; `.get`, because supplied ids have no base record.
        if base_records is not None and _non_fetched_digest_differs(
            base_records.get(entry["evidence_record_id"]), cited
        ):
            raise LabelRefused(
                ORIGIN_RECORD_UNKNOWN,
                f"record {entry['evidence_record_id']} cites a digest other than its base record's",
            )
        return kind
    if base_records is None:
        return kind
    record = base_records[entry["evidence_record_id"]]
    # Called by its module-global name at call time, so an in-memory disarm reaches it.
    if _replaced_by_retained_set(record, cited):
        return "fetched"
    return "synthetic"


def _kinds_over(
    package: dict,
    manifest: dict,
    kinds: dict[str, str],
    base_records: dict[str, dict] | None = None,
) -> dict[str, list[str]]:
    """Each control's cited-entry kinds, in `cited_records` order, by the per-record rule."""
    controls = {control["control_id"]: control for control in package["controls"]}
    per_control: dict[str, list[str]] = {}
    for control_id in manifest["control_ids"]:
        cited = _cited_ids(controls[control_id])
        unknown = sorted(record_id for record_id in cited if record_id not in kinds)
        if unknown:
            raise LabelRefused(
                ORIGIN_RECORD_UNKNOWN, f"control {control_id} cites unknown records {unknown}"
            )
        per_control[control_id] = [
            _cited_kind(entry, kinds, base_records)
            for entry in controls[control_id]["cited_records"]
        ]
    return per_control


def _origins_over(
    package: dict,
    manifest: dict,
    kinds: dict[str, str],
    base_records: dict[str, dict] | None = None,
) -> dict[str, str]:
    return {
        control_id: _origin_of(control_kinds)
        for control_id, control_kinds in _kinds_over(
            package, manifest, kinds, base_records
        ).items()
    }


def _index_names_the_materialised_manifest(index: dict, materialised_sha256: str) -> bool:
    """IN-01: True exactly when the index records this materialised manifest's digest."""
    return index.get("materialised_manifest_sha256") == materialised_sha256


def _retained_origins(
    package: dict, manifest: dict, retained_set: tuple[dict, dict]
) -> dict[str, str]:
    materialised, index = retained_set
    if manifest["retained_set_sha256"] is None:
        raise LabelRefused(
            ORIGIN_RETAINED_WITHOUT_DIGEST, "a retained set was supplied for a fixture-only run"
        )
    if index["base_fixture_corpus_sha256"] != manifest["fixture_corpus_sha256"]:
        raise LabelRefused(
            ORIGIN_RETAINED_NOT_BOUND, "the index's base digest is not the run's corpus digest"
        )
    materialised_sha256 = fixture_run.fixture_corpus_sha256(materialised)
    if materialised_sha256 != package["bindings"]["fixture_corpus_sha256"]:
        raise LabelRefused(
            ORIGIN_RETAINED_NOT_BOUND, "the materialised manifest is not the package's binding"
        )
    # IN-01 (D81-02): called by its module-global name at call time, so an in-memory disarm
    # reaches it.
    if not _index_names_the_materialised_manifest(index, materialised_sha256):
        raise LabelRefused(
            ORIGIN_RETAINED_NOT_BOUND,
            "the index's materialised digest is not the materialised manifest's",
        )
    kinds = _materialised_kinds(materialised)
    kinds.update(_supplied_kinds(materialised))
    by_index = sorted(
        entry["evidence_record_id"]
        for entry in index["records"]
        if entry["origin"] == retained.ORIGIN_RETAINED
    )
    by_source = sorted(record_id for record_id, kind in kinds.items() if kind == "fetched")
    if by_index != by_source:
        raise LabelRefused(
            ORIGIN_RETAINED_DISAGREES,
            f"index retained records {by_index} differ from materialised {by_source}",
        )
    return _origins_over(package, manifest, kinds)


def _fixture_kinds(
    manifest: dict, fixture_manifest: dict
) -> tuple[dict[str, str], dict[str, dict]]:
    """The bound fixture manifest's record kinds and base records; refused unless bound."""
    if not fixture_manifest_bound(manifest, fixture_manifest):
        raise LabelRefused(
            ORIGIN_FIXTURE_NOT_BOUND, "the fixture manifest is not the one the run binds"
        )
    fetched_allowed = manifest["retained_set_sha256"] is not None
    kinds = _record_kinds(fixture_manifest, fetched_allowed)
    kinds.update(_supplied_kinds(fixture_manifest))
    base_records = {record["evidence_record_id"]: record for record in fixture_manifest["records"]}
    return kinds, base_records


def cited_record_origins(
    package: dict, manifest: dict, fixture_manifest: dict
) -> dict[str, tuple[str, ...]]:
    """Each cited record's own origin, per control in the manifest's order (D5TRACE-02)."""
    per_control = _kinds_over(package, manifest, *_fixture_kinds(manifest, fixture_manifest))
    return {
        control_id: tuple(_origin_of([kind]) for kind in control_kinds)
        for control_id, control_kinds in per_control.items()
    }


def evidence_origins(
    package: dict,
    manifest: dict,
    fixture_manifest: dict,
    retained_set: tuple[dict, dict] | None = None,
) -> dict[str, str]:
    """Each control's evidence origin, in the manifest's control order (D76-04, D76-17, G76-01)."""
    kinds, base_records = _fixture_kinds(manifest, fixture_manifest)
    origins = _origins_over(package, manifest, kinds, base_records)
    if retained_set is not None:
        second = _retained_origins(package, manifest, retained_set)
        differing = sorted(
            control_id for control_id in origins if origins[control_id] != second[control_id]
        )
        if differing:
            raise LabelRefused(
                ORIGIN_RETAINED_DISAGREES,
                f"the retained set gives other origins for {differing}",
            )
    return origins


def manifest_digest(manifest_bytes: bytes) -> str:
    """The sha256 of the stored manifest bytes, the value a consumption record matches."""
    return hashlib.sha256(manifest_bytes).hexdigest()
