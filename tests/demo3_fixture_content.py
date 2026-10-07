"""Phase 36 fixture cases with injected, digest-bound observed content (R36-P1). Not a test file.

A clean case is a real `acquire_six_class_evidence` return over stub seams plus an injected
`observed_content` map `{evidence_record_id: {"slot_id": ..., "content": bytes}}` whose every byte
string hashes to its Phase 35 record digest, covering exactly the 24 design-record slots. Every
degraded case but the tampered one is produced by acquisition itself; the tampered case is the
one post-acquisition mutation, made on a deep copy. All values here are test-only and none is a
proposal for the D36-01 checkpoint (S12). This module must never be imported by `src`.

CONSTRUCTIONS values name the construction: `omit` (missing), `content`, `text`, `status`,
`slots`, `sample`, and `digest` (tampered).
"""

from __future__ import annotations

import copy
import hashlib
import json
from pathlib import Path

import demo2_fixture_corpus as corpus
import demo3_applicability_seam as seam
import demo3_synthetic_criteria as sc

import hayes_verify.demo2_evidence_acquisition as acquisition

REPO_ROOT = Path(__file__).resolve().parent.parent
DESIGN_RECORD_PATH = REPO_ROOT / "docs" / "demo3" / "PER_CONTROL_DESIGN_RECORD.json"

COMMIT = "a" * 40
CLASSES = acquisition.SIX_EVIDENCE_SOURCE_CLASSES
SUPPLIED = acquisition.SUPPLIED_EVIDENCE_SOURCE_CLASSES
REPOSITORY_CLASS = CLASSES[0]
KWARG_BY_CLASS = {
    "EMS_REPOSITORY_EVIDENCE": "repository_evidence_provider",
    "EMS_PLATFORM_EVIDENCE": "platform_evidence_provider",
    "EMS_SERVICE_EVIDENCE": "service_evidence_provider",
    "EMS_ORGANIZATIONAL_EVIDENCE": "organizational_evidence_provider",
    "EMS_APPLICATION_EVIDENCE": "application_evidence_provider",
    "EMS_EMS_EVIDENCE": "ems_evidence_provider",
}

DESIGN_ROWS = tuple(
    json.loads(DESIGN_RECORD_PATH.read_bytes().decode("utf-8"))["rows"]
)
CONTROL_IDS = tuple(row["control_id"] for row in DESIGN_ROWS)
SLOTS_BY_CONTROL = {
    row["control_id"]: tuple(slot["slot_id"] for slot in row["slots"]) for row in DESIGN_ROWS
}
CLASS_BY_CONTROL = {row["control_id"]: row["evidence_class"] for row in DESIGN_ROWS}
SHAPE_BY_SLOT = {
    slot["slot_id"]: slot["shape_basis"] for row in DESIGN_ROWS for slot in row["slots"]
}
SLOT_ORDER = tuple(
    slot_id for row in DESIGN_ROWS for slot_id in SLOTS_BY_CONTROL[row["control_id"]]
)
CLASS_BY_SLOT = {
    slot["slot_id"]: slot["evidence_class"] for row in DESIGN_ROWS for slot in row["slots"]
}
RECORD_ID_BY_SLOT = {slot_id: f"EV-{index:04d}" for index, slot_id in enumerate(SLOT_ORDER, 1)}
EXTRA_ID_START = 101

TAMPER_DIGEST = hashlib.sha256(b"tampered").hexdigest()
DEGRADED_KINDS = ("missing", "malformed", "conflicting", "insufficient", "unsupported", "tampered")
CLEAN = "CLEAN"
CODE_CHANGED = "CODE_CHANGED"

PROBLEM_STATUSES = (
    "SOURCE_UNAVAILABLE",
    "EVIDENCE_RECORD_MALFORMED",
    "EVIDENCE_SUPPLIED_METADATA_MALFORMED",
    "EVIDENCE_RECORD_ID_NOT_UNIQUE",
)


def _json_bytes(document: object) -> bytes:
    return json.dumps(document, sort_keys=True).encode("utf-8")


def _sample_bytes(node_count: int) -> bytes:
    nodes = [
        {"number": number, "closingIssuesReferences": {"totalCount": 1}}
        for number in range(1, node_count + 1)
    ]
    return _json_bytes({"data": {"repository": {"pullRequests": {"nodes": nodes}}}})


def _environments_bytes(environment_count: int, reviewer_count: int) -> bytes:
    environments = [
        {
            "name": f"fixture-environment-{number}",
            "protection_rules": [
                {
                    "type": "required_reviewers",
                    "reviewers": [
                        {"type": "User", "reviewer": {"login": f"fixture-reviewer-{n}"}}
                        for n in range(1, reviewer_count + 1)
                    ],
                }
            ],
        }
        for number in range(1, environment_count + 1)
    ]
    return _json_bytes({"total_count": environment_count, "environments": environments})


def _rulesets_bytes(tag_pattern: str) -> bytes:
    return _json_bytes(
        [
            {
                "id": 1,
                "target": "branch",
                "conditions": {"ref_name": {"include": ["~DEFAULT_BRANCH"], "exclude": []}},
            },
            {
                "id": 2,
                "target": "tag",
                "conditions": {"ref_name": {"include": [tag_pattern], "exclude": []}},
            },
        ]
    )


_WORKFLOW_TEXT = "name: fixture\non: push\njobs:\n  build:\n    runs-on: fixture-runner\n"

CLEAN_CONTENT: dict[str, bytes] = {
    "S009_BRANCH_PROTECTION": _json_bytes({"enforce_admins": {"enabled": True}}),
    "S010_BRANCH_PROTECTION": _json_bytes(
        {"required_pull_request_reviews": {"required_approving_review_count": 2}}
    ),
    "S011_CODEOWNERS_BLOB": b"* @fixture-owner\n",
    "S011_BRANCH_PROTECTION": _json_bytes(
        {"required_pull_request_reviews": {"require_code_owner_reviews": True}}
    ),
    "S012_BRANCH_PROTECTION": _json_bytes({"required_signatures": {"enabled": True}}),
    "S013_RULESETS": _rulesets_bytes(sc.SYNTHETIC_ONLY_TAG_PATTERN),
    "S014_PULL_REQUESTS": _sample_bytes(25),
    "S015_REPOSITORY_METADATA": _json_bytes({"is_template": True}),
    "S017_STANDARD_BLOB": b"# Standard document\n\nA short fixture document.\n",
    "S018_REPOSITORY_METADATA": _json_bytes(
        {"security_and_analysis": {"secret_scanning": {"status": "enabled"}}}
    ),
    "S019_VULNERABILITY_ALERTS": _json_bytes({"status": 204}),
    "S020_LICENSE": _json_bytes({"license": {"key": "mit", "spdx_id": "MIT"}}),
    "S021_SBOM": _json_bytes({"sbom": {"packages": [{"name": "fixture-package"}]}}),
    "S022_REPOSITORY_METADATA": _json_bytes(
        {"security_and_analysis": {"dependabot_security_updates": {"status": "enabled"}}}
    ),
    "S022_VULNERABILITY_ALERTS": _json_bytes({"status": 204}),
    "S033_WORKFLOW_BLOB": (_WORKFLOW_TEXT + "    steps:\n      - run: npm ci\n").encode("utf-8"),
    "S039_ENVIRONMENTS": _environments_bytes(2, 2),
    "S039_WORKFLOW_BLOB": (_WORKFLOW_TEXT + "    environment: fixture-environment-1\n").encode(
        "utf-8"
    ),
    "S042_WORKFLOW_BLOB": (
        _WORKFLOW_TEXT + "    steps:\n      - run: " + sc.SYNTHETIC_ONLY_SCANNER_TOKEN + "\n"
    ).encode("utf-8"),
    "S079_COMMUNITY_PROFILE": _json_bytes(
        {"files": {"readme": {"name": "README"}, "security": {"name": "SECURITY"}}}
    ),
}

MISMATCH_CONTENT: dict[str, dict[str, bytes]] = {
    "EMS-CTRL-009": {"S009_BRANCH_PROTECTION": _json_bytes({"enforce_admins": {"enabled": False}})},
    "EMS-CTRL-010": {
        "S010_BRANCH_PROTECTION": _json_bytes(
            {"required_pull_request_reviews": {"required_approving_review_count": 1}}
        )
    },
    "EMS-CTRL-011": {"S011_CODEOWNERS_BLOB": b""},
    "EMS-CTRL-012": {
        "S012_BRANCH_PROTECTION": _json_bytes({"required_signatures": {"enabled": False}})
    },
    "EMS-CTRL-013": {"S013_RULESETS": _rulesets_bytes(sc.SYNTHETIC_ONLY_OTHER_PATTERN)},
    "EMS-CTRL-014": {
        "S014_PULL_REQUESTS": _json_bytes(
            {
                "data": {
                    "repository": {
                        "pullRequests": {
                            "nodes": [{"number": 1, "closingIssuesReferences": {"totalCount": 0}}]
                            + [
                                {"number": n, "closingIssuesReferences": {"totalCount": 1}}
                                for n in range(2, 26)
                            ]
                        }
                    }
                }
            }
        )
    },
    "EMS-CTRL-015": {"S015_REPOSITORY_METADATA": _json_bytes({"is_template": False})},
    "EMS-CTRL-017": {"S017_STANDARD_BLOB": b""},
    "EMS-CTRL-018": {
        "S018_REPOSITORY_METADATA": _json_bytes(
            {"security_and_analysis": {"secret_scanning": {"status": "disabled"}}}
        )
    },
    "EMS-CTRL-019": {"S019_VULNERABILITY_ALERTS": _json_bytes({"status": 404})},
    "EMS-CTRL-020": {"S020_LICENSE": _json_bytes({"license": None})},
    "EMS-CTRL-021": {"S021_SBOM": _json_bytes({"sbom": {"packages": []}})},
    "EMS-CTRL-022": {
        "S022_REPOSITORY_METADATA": _json_bytes(
            {"security_and_analysis": {"dependabot_security_updates": {"status": "disabled"}}}
        )
    },
    "EMS-CTRL-039": {"S039_ENVIRONMENTS": _environments_bytes(1, 1)},
    "EMS-CTRL-042": {"S042_WORKFLOW_BLOB": _WORKFLOW_TEXT.encode("utf-8")},
    "EMS-CTRL-079": {
        "S079_COMMUNITY_PROFILE": _json_bytes(
            {"files": {"readme": {"name": "README"}, "security": None}}
        )
    },
}

# Phase 35 accepts two records for one supplied class (probed 2026-10-07: status ACQUIRED for
# each of the four supplied classes), so the supplied conflicting construction is content-level.
MALFORMED_STATUS_CONTROLS = (
    "EMS-CTRL-017",
    "EMS-CTRL-033",
    "EMS-CTRL-030",
    "EMS-CTRL-052",
    "EMS-CTRL-062",
    "EMS-CTRL-075",
)
INSUFFICIENT_SLOT = {
    "EMS-CTRL-011": "S011_BRANCH_PROTECTION",
    "EMS-CTRL-022": "S022_VULNERABILITY_ALERTS",
    "EMS-CTRL-039": "S039_WORKFLOW_BLOB",
}
SAMPLE_CONTROL = "EMS-CTRL-014"


def _first_published_slot(control_id: str) -> str:
    for slot_id in SLOTS_BY_CONTROL[control_id]:
        if SHAPE_BY_SLOT[slot_id] == "PUBLISHED_API_SHAPE":
            return slot_id
    raise ValueError(f"{control_id} has no published-shape slot")


def _malformed_construction(control_id: str) -> str:
    if control_id == "EMS-CTRL-042":
        return "text"
    return "status" if control_id in MALFORMED_STATUS_CONTROLS else "content"


def _insufficient_construction(control_id: str) -> str:
    if control_id in INSUFFICIENT_SLOT:
        return "slots"
    return "sample" if control_id == SAMPLE_CONTROL else "status"


def _construction_for(control_id: str, kind: str) -> str:
    if kind == "missing":
        return "omit"
    if kind == "malformed":
        return _malformed_construction(control_id)
    if kind == "conflicting":
        return "content"
    if kind == "insufficient":
        return _insufficient_construction(control_id)
    if kind == "unsupported":
        return "status"
    if kind == "tampered":
        return "digest"
    raise ValueError(f"unknown kind {kind!r}")


CONSTRUCTIONS: dict[tuple[str, str], str] = {
    (control_id, kind): _construction_for(control_id, kind)
    for control_id in CONTROL_IDS
    for kind in DEGRADED_KINDS
}


def _expected_status_for(control_id: str, kind: str) -> str | None:
    construction = CONSTRUCTIONS[(control_id, kind)]
    if construction != "status":
        return None
    if kind == "unsupported":
        return "SOURCE_UNAVAILABLE"
    if kind == "insufficient":
        return "ACQUISITION_INCOMPLETE"
    if CLASS_BY_CONTROL[control_id] in SUPPLIED:
        return "EVIDENCE_SUPPLIED_METADATA_MALFORMED"
    return "EVIDENCE_RECORD_MALFORMED"


EXPECTED_STATUS: dict[tuple[str, str], str | None] = {
    key: _expected_status_for(*key) for key in CONSTRUCTIONS
}


def FOLLOW_ON(control_id: str, kind: str, criteria: dict | None = None) -> str:
    """`CLEAN` for every insufficient construction, `CODE_CHANGED` for everything else.

    `criteria` is accepted so a caller may pass its regime; the table is regime-independent."""
    if (control_id, kind) not in CONSTRUCTIONS:
        raise ValueError(f"unknown construction {(control_id, kind)!r}")
    return CLEAN if kind == "insufficient" else CODE_CHANGED


# ---------------------------------------------------------------------------------------------
# Building a case through acquisition
# ---------------------------------------------------------------------------------------------


def _stub_seam(value: object):
    def _seam() -> object:
        return value

    return _seam


def _raising_seam():
    def _seam() -> dict:
        raise RuntimeError("the degraded seam could not answer")

    return _seam


def _plain_record(cls: str, slot_id: str, record_id: str, content: bytes) -> dict:
    return {
        "evidence_record_id": record_id,
        "evidence_source_class": cls,
        "source": f"fixture:synthetic/{slot_id.lower()}/{record_id}",
        "acquisition_method": "FIXTURE_PUBLISHED_REPLY",
        "recorded_at_utc": "2026-10-05T00:00:00Z",
        "content_sha256": hashlib.sha256(content).hexdigest(),
    }


def _profile() -> dict:
    return {
        "controls": [
            {"control_id": row["control_id"], "evidence_source_classes": [row["evidence_class"]]}
            for row in DESIGN_ROWS
        ]
    }


def _target() -> dict:
    return {"refusal": None, "repository_name": "owner/repo", "commit_sha": COMMIT}


def _variant(slot_id: str, data: bytes) -> bytes:
    """Same fact, different bytes: one extra JSON key, or one trailing newline."""
    if SHAPE_BY_SLOT[slot_id] != "PUBLISHED_API_SHAPE":
        return data + b"\n"
    document = json.loads(data.decode("utf-8"))
    if isinstance(document, list):
        document[0]["fixture_variant"] = 2
    else:
        document["fixture_variant"] = 2
    return _json_bytes(document)


def _base_content(slot_id: str) -> bytes:
    cls = CLASS_BY_SLOT[slot_id]
    return corpus.artifact_bytes(cls) if cls in SUPPLIED else CLEAN_CONTENT[slot_id]


def _class_records(contents: dict, extras: list) -> dict:
    """`{class: [(record_id, slot_id, bytes)]}` in design order, extras after the base records."""
    by_class: dict[str, list] = {cls: [] for cls in CLASSES}
    for slot_id in SLOT_ORDER:
        by_class[CLASS_BY_SLOT[slot_id]].append(
            (RECORD_ID_BY_SLOT[slot_id], slot_id, contents[slot_id])
        )
    for record_id, slot_id, data in extras:
        by_class[CLASS_BY_SLOT[slot_id]].append((record_id, slot_id, data))
    return by_class


def _envelope(cls: str, held: list) -> dict:
    if cls in SUPPLIED:
        base_id = held[0][0]
        envelope = dict(corpus.seam_for(cls, evidence_record_id=base_id)())
        records = list(envelope["records"])
        template = records[0]
        for record_id, _slot, data in held[1:]:
            records.append(
                dict(
                    template,
                    evidence_record_id=record_id,
                    content_sha256=hashlib.sha256(data).hexdigest(),
                )
            )
        envelope["records"] = tuple(records)
        return envelope
    records = tuple(_plain_record(cls, slot, rid, data) for rid, slot, data in held)
    if cls == REPOSITORY_CLASS:
        return {"records": records, "missing_paths": (), "read_error": None, "commit_sha": COMMIT}
    return {"records": records, "read_error": None}


def _apply_status(cls: str, envelope: dict, problem: str) -> object:
    if problem == "SOURCE_UNAVAILABLE":
        return None
    if problem == "EVIDENCE_RECORD_MALFORMED":
        if cls in SUPPLIED:
            raise ValueError("a malformed record status is built on the plain classes only")
        records = list(envelope["records"])
        records[0] = dict(records[0], acquisition_method="not a code")
        return dict(envelope, records=tuple(records))
    if problem == "EVIDENCE_SUPPLIED_METADATA_MALFORMED":
        if cls not in SUPPLIED:
            raise ValueError("malformed supplied metadata is built on a supplied class only")
        return dict(envelope, slot_id="S000_NOT_THE_DESIGN_SLOT")
    if problem == "EVIDENCE_RECORD_ID_NOT_UNIQUE":
        records = list(envelope["records"])
        return dict(envelope, records=tuple(records + [dict(records[0])]))
    raise ValueError(f"unknown status override {problem!r}")


def build_case(
    *,
    content_overrides: dict | None = None,
    omitted_slots=(),
    extra_records=(),
    status_overrides: dict | None = None,
    minimum_count_overrides: dict | None = None,
    criteria: dict | None = None,
) -> dict:
    """One case: `acquisition_output`, `observed_content`, `applicability`, `criteria`.

    `extra_records` is a sequence of `(slot_id, bytes)`; `status_overrides` maps a class to one of
    `PROBLEM_STATUSES`; `minimum_count_overrides` maps a class to a count."""
    overrides = dict(content_overrides or {})
    for slot_id in list(overrides) + list(omitted_slots) + [s for s, _d in extra_records]:
        if slot_id not in CLASS_BY_SLOT:
            raise ValueError(f"unknown slot {slot_id!r}")
    for slot_id in overrides:
        if CLASS_BY_SLOT[slot_id] in SUPPLIED:
            raise ValueError("supplied slot content is the recorded artifact; it is not overridden")
    contents = {slot_id: overrides.get(slot_id, _base_content(slot_id)) for slot_id in SLOT_ORDER}
    extras = [
        (f"EV-{EXTRA_ID_START + offset:04d}", slot_id, data)
        for offset, (slot_id, data) in enumerate(extra_records)
    ]
    by_class = _class_records(contents, extras)
    statuses = dict(status_overrides or {})
    counts = dict.fromkeys(CLASSES, 1)
    counts.update(minimum_count_overrides or {})
    arguments: dict = {
        "profile_provider": _stub_seam(_profile()),
        "target_provider": _stub_seam(_target()),
        "minimum_counts": counts,
    }
    for cls in CLASSES:
        envelope: object = _envelope(cls, by_class[cls])
        if cls in statuses:
            envelope = _apply_status(cls, envelope, statuses[cls])
        arguments[KWARG_BY_CLASS[cls]] = (
            _raising_seam() if envelope is None else _stub_seam(envelope)
        )
    output = acquisition.acquire_six_class_evidence(**arguments)
    omitted = set(omitted_slots)
    observed = {
        record_id: {"slot_id": slot_id, "content": data}
        for held in by_class.values()
        for record_id, slot_id, data in held
        if slot_id not in omitted
    }
    return {
        "acquisition_output": output,
        "observed_content": observed,
        "applicability": seam.seam_applicability_records(CONTROL_IDS),
        "criteria": sc.all_admitted_test_criteria() if criteria is None else criteria,
    }


def clean_case(criteria: dict | None = None) -> dict:
    return build_case(criteria=criteria)


def mismatch_case(control_id: str, criteria: dict | None = None) -> dict:
    if control_id not in MISMATCH_CONTENT:
        raise ValueError(f"{control_id} is not one of the 16 asked controls")
    return build_case(content_overrides=MISMATCH_CONTENT[control_id], criteria=criteria)


def _ruled_sample_size(criteria: dict | None) -> int | None:
    regime = sc.all_admitted_test_criteria() if criteria is None else criteria
    entry = regime.get(SAMPLE_CONTROL)
    value = entry.get("ruled_values", {}).get("SAMPLE_SIZE") if isinstance(entry, dict) else None
    if isinstance(value, int) and not isinstance(value, bool) and value > 0:
        return value
    return None


def _class_record_count(cls: str) -> int:
    return sum(1 for slot_id in SLOT_ORDER if CLASS_BY_SLOT[slot_id] == cls)


def _tampered(case: dict, control_id: str) -> dict:
    mutated = copy.deepcopy(case)
    cls = CLASS_BY_CONTROL[control_id]
    record_id = RECORD_ID_BY_SLOT[SLOTS_BY_CONTROL[control_id][0]]
    entry = mutated["acquisition_output"]["classes"][cls]
    for field in ("records", "observations"):
        for item in entry[field]:
            if item["evidence_record_id"] == record_id:
                item["content_sha256"] = TAMPER_DIGEST
    return mutated


def degraded_case(control_id: str, kind: str, criteria: dict | None = None) -> dict:
    """The pre-registered construction of `kind` for `control_id`; the rest stays clean."""
    if (control_id, kind) not in CONSTRUCTIONS:
        raise ValueError(f"unknown construction {(control_id, kind)!r}")
    slots = SLOTS_BY_CONTROL[control_id]
    cls = CLASS_BY_CONTROL[control_id]
    if kind == "missing":
        return build_case(omitted_slots=slots, criteria=criteria)
    if kind == "malformed":
        construction = CONSTRUCTIONS[(control_id, kind)]
        if construction == "content":
            overrides = {_first_published_slot(control_id): b"{not json"}
            return build_case(content_overrides=overrides, criteria=criteria)
        if construction == "text":
            overrides = {"S042_WORKFLOW_BLOB": b"\xff\xfe"}
            return build_case(content_overrides=overrides, criteria=criteria)
        problem = EXPECTED_STATUS[(control_id, kind)]
        return build_case(status_overrides={cls: problem}, criteria=criteria)
    if kind == "conflicting":
        first = slots[0]
        extra = ((first, _variant(first, _base_content(first))),)
        return build_case(extra_records=extra, criteria=criteria)
    if kind == "insufficient":
        construction = CONSTRUCTIONS[(control_id, kind)]
        size = _ruled_sample_size(criteria)
        if construction == "sample" and size is None:
            construction = "status"
        if construction == "slots":
            return build_case(omitted_slots=(INSUFFICIENT_SLOT[control_id],), criteria=criteria)
        if construction == "sample":
            overrides = {"S014_PULL_REQUESTS": _sample_bytes(size - 1)}
            return build_case(content_overrides=overrides, criteria=criteria)
        counts = {cls: _class_record_count(cls) + 1}
        return build_case(minimum_count_overrides=counts, criteria=criteria)
    if kind == "unsupported":
        return build_case(status_overrides={cls: "SOURCE_UNAVAILABLE"}, criteria=criteria)
    return _tampered(build_case(criteria=criteria), control_id)
