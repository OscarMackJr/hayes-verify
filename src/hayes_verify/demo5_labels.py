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

D5LABEL-02 (D76-04, D76-17): `evidence_origins` labels each control target-fetched, synthetic
fixture, supplied placeholder or mixed, from the package's cited records and the fixture manifest
the run binds by `fixture_corpus_sha256` (agent pick (not a ruling): the fixture manifest is an
input, refused unless its canonical digest is the bound one). A control citing no record is
refused; no default origin exists (D76-04). The slots are `run_service_retained.WORKFLOW_SLOTS`,
imported, not retyped.

R76-P3, selected "Keep deviation + contrast test (Recommended)": a workflow slot counts as fetched
only when `retained_set_sha256` is non-null. When it is null, no target material was retained
(D45-04), so every non-placeholder control is synthetic fixture. This deviates from D76-17's "by
the same rule as the Phase 75 disclosure", which would label 033 and 042 target-fetched in a plain
fixture run.

When the retained set is supplied (D76-17), its index and materialised manifest must be bound to
the run, and the origins they imply must agree with the ones derived from the package's records,
or the derivation is refused (`ORIGIN_RETAINED_DISAGREES`).

D5LABEL-03: `placeholder_controls` and `placeholder_label_problems` cross-check the supplied
placeholders against the terminal record's synthetic-controls label.

It reads only its arguments: no file, no clock, no environment, no network, and it writes nothing.
"""

from __future__ import annotations

import hashlib
import re
from typing import Final

import hayes_verify.demo3_fixture_run as fixture_run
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

_CONTROL_ID_PATTERN: Final[str] = r"EMS-CTRL-\d{3}"


class LabelRefused(ValueError):
    """A refused label or origin. `code` names the rule; the message never carries a path."""

    def __init__(self, code: str, detail: str) -> None:
        super().__init__(f"{code}: {detail}")
        self.code = code


def _well_formed(consumption: object) -> bool:
    if not isinstance(consumption, dict) or set(consumption) != CONSUMPTION_KEYS:
        return False
    if not all(isinstance(consumption[key], str) for key in _TEXT_KEYS):
        return False
    version = consumption["schema_version"]
    return isinstance(version, int) and not isinstance(version, bool)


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


def _origins_over(package: dict, manifest: dict, kinds: dict[str, str]) -> dict[str, str]:
    controls = {control["control_id"]: control for control in package["controls"]}
    origins: dict[str, str] = {}
    for control_id in manifest["control_ids"]:
        cited = _cited_ids(controls[control_id])
        unknown = sorted(record_id for record_id in cited if record_id not in kinds)
        if unknown:
            raise LabelRefused(
                ORIGIN_RECORD_UNKNOWN, f"control {control_id} cites unknown records {unknown}"
            )
        origins[control_id] = _origin_of([kinds[record_id] for record_id in cited])
    return origins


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
    if (
        fixture_run.fixture_corpus_sha256(materialised)
        != package["bindings"]["fixture_corpus_sha256"]
    ):
        raise LabelRefused(
            ORIGIN_RETAINED_NOT_BOUND, "the materialised manifest is not the package's binding"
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


def evidence_origins(
    package: dict,
    manifest: dict,
    fixture_manifest: dict,
    retained_set: tuple[dict, dict] | None = None,
) -> dict[str, str]:
    """Each control's evidence origin, in the manifest's control order (D76-04, D76-17, R76-P3)."""
    if fixture_run.fixture_corpus_sha256(fixture_manifest) != manifest["fixture_corpus_sha256"]:
        raise LabelRefused(
            ORIGIN_FIXTURE_NOT_BOUND, "the fixture manifest is not the one the run binds"
        )
    fetched_allowed = manifest["retained_set_sha256"] is not None
    kinds = _record_kinds(fixture_manifest, fetched_allowed)
    kinds.update(_supplied_kinds(fixture_manifest))
    origins = _origins_over(package, manifest, kinds)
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
