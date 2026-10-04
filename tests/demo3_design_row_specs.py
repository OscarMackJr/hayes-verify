"""Closed vocabularies and the 21 authored Hayes proposals for the per-control design record.

Not a test file itself. Data only: every entry is a Hayes proposal (34-02, DESIGN-01, D34-06,
D34-07, D34-08), drawn from the v5.0 per-control research. Nothing here is a developer ruling or an
EMS value. A threshold the developer has not ruled is listed under `unruled_thresholds` and its
`expected` is `UNRULED`; no number or pattern is chosen here.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo3_design_record.py
"""

from __future__ import annotations

from typing import Final

PROPOSAL_LABEL: Final[str] = "Hayes proposal"

UNSUPPORTED_REASON_CODES: Final[tuple[str, ...]] = (
    "EMS_ISSUED_RECORD_ONLY",
    "OWNER_ISSUED_RECORD_ONLY",
    "SHAPE_UNKNOWN",
)

COMPARISON_KINDS: Final[tuple[str, ...]] = (
    "FIELD_EQUALS",
    "FIELD_IN_SET",
    "FIELD_AT_LEAST",
    "ARTIFACT_PRESENT",
    "TEXT_PATTERN_PRESENT",
)

PRESENCE_COMPARISON_KINDS: Final[frozenset[str]] = frozenset(
    {"ARTIFACT_PRESENT", "TEXT_PATTERN_PRESENT"}
)

UNRULED_THRESHOLD_KINDS: Final[tuple[str, ...]] = (
    "FRESHNESS_WINDOW",
    "SAMPLE_SIZE",
    "REVIEW_COUNT",
    "TAG_PATTERN",
)

UNRULED_EXPECTED: Final[str] = "UNRULED"

SLOT_SOURCES: Final[tuple[str, ...]] = (
    "GITHUB_REST_REPOSITORY_METADATA",
    "GITHUB_REST_BRANCH_PROTECTION",
    "GITHUB_REST_RULESETS",
    "GITHUB_REST_VULNERABILITY_ALERTS",
    "GITHUB_REST_LICENSE",
    "GITHUB_REST_DEPENDENCY_GRAPH_SBOM",
    "GITHUB_REST_ENVIRONMENTS",
    "GITHUB_REST_COMMUNITY_PROFILE",
    "GITHUB_REST_COMMIT",
    "GITHUB_GRAPHQL_PULL_REQUESTS",
    "REPOSITORY_BLOB_AT_PINNED_SHA",
    "SUPPLIED_DIGEST_BOUND_ARTIFACT",
)

SHAPE_BASES: Final[tuple[str, ...]] = (
    "PUBLISHED_API_SHAPE",
    "REPOSITORY_BLOB_CONTENT",
    "NO_REAL_EXEMPLAR",
)

MINIMUM_COUNT_BASES: Final[tuple[str, ...]] = ("DECLARED",)

DISCLOSURE_CODES: Final[tuple[str, ...]] = (
    "EVIDENCE_AUTHORITY_DISAGREEMENT_NOT_REPRODUCED_AT_PIN",
)

_PROTECTION: Final[str] = "GITHUB_REST_BRANCH_PROTECTION"
_METADATA: Final[str] = "GITHUB_REST_REPOSITORY_METADATA"
_BLOB: Final[str] = "REPOSITORY_BLOB_AT_PINNED_SHA"
_SUPPLIED: Final[str] = "SUPPLIED_DIGEST_BOUND_ARTIFACT"

ROW_SPECS: Final[dict[str, dict]] = {
    "EMS-CTRL-009": {
        "slots": [{"slot_id": "S009_BRANCH_PROTECTION", "source": _PROTECTION, "minimum_count": 1}],
        "observation": {
            "reads": "enforce_admins.enabled",
            "statement": "Protection settings of the pinned default branch are read as set.",
        },
        "criterion": {
            "comparison_kind": "FIELD_EQUALS",
            "expected": "true",
            "unruled_thresholds": [],
            "statement": "Administrator enforcement is observed as enabled on the default branch.",
        },
    },
    "EMS-CTRL-010": {
        "slots": [{"slot_id": "S010_BRANCH_PROTECTION", "source": _PROTECTION, "minimum_count": 1}],
        "observation": {
            "reads": "required_pull_request_reviews.required_approving_review_count",
            "statement": "The required approving review count is read from the protection reply.",
        },
        "criterion": {
            "comparison_kind": "FIELD_AT_LEAST",
            "expected": "UNRULED",
            "unruled_thresholds": ["REVIEW_COUNT"],
            "statement": "The review count is compared to a threshold the developer has not ruled.",
        },
    },
    "EMS-CTRL-011": {
        "slots": [
            {"slot_id": "S011_CODEOWNERS_BLOB", "source": _BLOB, "minimum_count": 1},
            {"slot_id": "S011_BRANCH_PROTECTION", "source": _PROTECTION, "minimum_count": 1},
        ],
        "observation": {
            "reads": "CODEOWNERS blob path at the pinned SHA",
            "statement": "Presence of a CODEOWNERS file is read; enforcement is a second fact.",
        },
        "criterion": {
            "comparison_kind": "ARTIFACT_PRESENT",
            "expected": "present",
            "unruled_thresholds": [],
            "statement": "A CODEOWNERS file is observed; presence alone is bound to that fact.",
        },
    },
    "EMS-CTRL-012": {
        "slots": [{"slot_id": "S012_BRANCH_PROTECTION", "source": _PROTECTION, "minimum_count": 1}],
        "observation": {
            "reads": "required_signatures.enabled",
            "statement": "The signature requirement of the default branch is read as set.",
        },
        "criterion": {
            "comparison_kind": "FIELD_EQUALS",
            "expected": "true",
            "unruled_thresholds": [],
            "statement": "Required signatures are observed as enabled on the default branch.",
        },
    },
    "EMS-CTRL-013": {
        "slots": [
            {"slot_id": "S013_RULESETS", "source": "GITHUB_REST_RULESETS", "minimum_count": 1}
        ],
        "observation": {
            "reads": "rulesets[].target and rulesets[].conditions.ref_name.include",
            "statement": "Tag-target rulesets and the tag patterns they name are read.",
        },
        "criterion": {
            "comparison_kind": "FIELD_IN_SET",
            "expected": "UNRULED",
            "unruled_thresholds": ["TAG_PATTERN"],
            "statement": "Ruleset tag patterns are compared to a set the developer has not ruled.",
        },
    },
    "EMS-CTRL-014": {
        "slots": [
            {
                "slot_id": "S014_PULL_REQUESTS",
                "source": "GITHUB_GRAPHQL_PULL_REQUESTS",
                "minimum_count": 1,
            }
        ],
        "observation": {
            "reads": "closingIssuesReferences.totalCount over a pull request sample",
            "statement": "Issue linkage is read per pull request over a sample.",
        },
        "criterion": {
            "comparison_kind": "FIELD_AT_LEAST",
            "expected": "UNRULED",
            "unruled_thresholds": ["SAMPLE_SIZE"],
            "statement": "Linkage is compared over a sample size the developer has not ruled.",
        },
    },
    "EMS-CTRL-015": {
        "slots": [{"slot_id": "S015_REPOSITORY_METADATA", "source": _METADATA, "minimum_count": 1}],
        "observation": {
            "reads": "is_template",
            "statement": "The template flag of the repository metadata is read.",
        },
        "criterion": {
            "comparison_kind": "FIELD_EQUALS",
            "expected": "true",
            "unruled_thresholds": [],
            "statement": "The repository is observed as marked a template; no wider meaning.",
        },
    },
    "EMS-CTRL-017": {
        "slots": [{"slot_id": "S017_STANDARD_BLOB", "source": _BLOB, "minimum_count": 1}],
        "observation": {
            "reads": "declared standard document path at the pinned SHA",
            "statement": "Presence of a standard document at a declared path is read.",
        },
        "criterion": {
            "comparison_kind": "ARTIFACT_PRESENT",
            "expected": "present",
            "unruled_thresholds": [],
            "statement": "A standard document is observed; its content adequacy is not judged.",
        },
    },
    "EMS-CTRL-018": {
        "slots": [{"slot_id": "S018_REPOSITORY_METADATA", "source": _METADATA, "minimum_count": 1}],
        "observation": {
            "reads": "security_and_analysis.secret_scanning.status",
            "statement": "The secret scanning status is read from the repository metadata.",
        },
        "criterion": {
            "comparison_kind": "FIELD_EQUALS",
            "expected": "enabled",
            "unruled_thresholds": [],
            "statement": "Secret scanning is observed as enabled; an absent block is a read error.",
        },
    },
    "EMS-CTRL-019": {
        "slots": [
            {
                "slot_id": "S019_VULNERABILITY_ALERTS",
                "source": "GITHUB_REST_VULNERABILITY_ALERTS",
                "minimum_count": 1,
            }
        ],
        "observation": {
            "reads": "HTTP status of the vulnerability-alerts endpoint",
            "statement": "Enablement of vulnerability alerts is read; alert counts are not read.",
        },
        "criterion": {
            "comparison_kind": "FIELD_EQUALS",
            "expected": "204",
            "unruled_thresholds": [],
            "statement": "Vulnerability alerts are observed as enabled by the endpoint status.",
        },
    },
    "EMS-CTRL-020": {
        "slots": [{"slot_id": "S020_LICENSE", "source": "GITHUB_REST_LICENSE", "minimum_count": 1}],
        "observation": {
            "reads": "license.spdx_id",
            "statement": "The declared license identifier is read.",
        },
        "criterion": {
            "comparison_kind": "ARTIFACT_PRESENT",
            "expected": "present",
            "unruled_thresholds": [],
            "statement": "A license is observed as declared; compatibility is not judged.",
        },
    },
    "EMS-CTRL-021": {
        "slots": [
            {
                "slot_id": "S021_SBOM",
                "source": "GITHUB_REST_DEPENDENCY_GRAPH_SBOM",
                "minimum_count": 1,
            }
        ],
        "observation": {
            "reads": "sbom.packages",
            "statement": "The dependency graph SBOM reply is read for a package list.",
        },
        "criterion": {
            "comparison_kind": "ARTIFACT_PRESENT",
            "expected": "present",
            "unruled_thresholds": [],
            "statement": "A graph-derived SBOM is observed; it is not project SBOM generation.",
        },
    },
    "EMS-CTRL-022": {
        "slots": [
            {"slot_id": "S022_REPOSITORY_METADATA", "source": _METADATA, "minimum_count": 1},
            {
                "slot_id": "S022_VULNERABILITY_ALERTS",
                "source": "GITHUB_REST_VULNERABILITY_ALERTS",
                "minimum_count": 1,
            },
        ],
        "observation": {
            "reads": "security_and_analysis.dependabot_security_updates.status",
            "statement": "Security update status and alert enablement are read as two signals.",
        },
        "criterion": {
            "comparison_kind": "FIELD_EQUALS",
            "expected": "enabled",
            "unruled_thresholds": [],
            "statement": "Security updates are observed as enabled; triage is not observable.",
        },
    },
    "EMS-CTRL-030": {
        "slots": [{"slot_id": "S030_DR_TEST_RECORD", "source": _SUPPLIED, "minimum_count": 1}],
        "observation": {
            "reads": "supplied disaster recovery test record",
            "statement": "A supplied record of a recovery test is read, bound by digest.",
        },
        "unsupported_note": (
            "A recovery test record is owner-issued and has no published shape; "
            "its freshness window and outcome criterion are unruled."
        ),
    },
    "EMS-CTRL-033": {
        "slots": [{"slot_id": "S033_WORKFLOW_BLOB", "source": _BLOB, "minimum_count": 1}],
        "observation": {
            "reads": "workflow file text at the pinned SHA",
            "statement": "Workflow text is read for a lockfile-pinned install step.",
        },
        "criterion": {
            "comparison_kind": "TEXT_PATTERN_PRESENT",
            "expected": "lockfile-pinned install command",
            "unruled_thresholds": [],
            "statement": "A lockfile-pinned install is observed; rebuild is out of scope.",
        },
    },
    "EMS-CTRL-039": {
        "slots": [
            {
                "slot_id": "S039_ENVIRONMENTS",
                "source": "GITHUB_REST_ENVIRONMENTS",
                "minimum_count": 1,
            },
            {"slot_id": "S039_WORKFLOW_BLOB", "source": _BLOB, "minimum_count": 1},
        ],
        "observation": {
            "reads": "environments[].protection_rules[].reviewers",
            "statement": "Environment reviewer rules and release workflow text are read.",
        },
        "criterion": {
            "comparison_kind": "FIELD_AT_LEAST",
            "expected": "UNRULED",
            "unruled_thresholds": ["REVIEW_COUNT"],
            "statement": "Environment reviewers are compared to an unruled count.",
        },
    },
    "EMS-CTRL-042": {
        "slots": [{"slot_id": "S042_WORKFLOW_BLOB", "source": _BLOB, "minimum_count": 1}],
        "observation": {
            "reads": "workflow file text at the pinned SHA",
            "statement": "Workflow text is read for the name of an infrastructure scanner.",
        },
        "criterion": {
            "comparison_kind": "TEXT_PATTERN_PRESENT",
            "expected": "infrastructure scanner name",
            "unruled_thresholds": [],
            "statement": "A scanner name is observed in workflow text; only presence is read.",
        },
    },
    "EMS-CTRL-052": {
        "slots": [{"slot_id": "S052_ATTRIBUTION_RECORD", "source": _SUPPLIED, "minimum_count": 1}],
        "observation": {
            "reads": "supplied organization policy statement or attribution manifest",
            "statement": "A supplied policy statement or manifest is read, bound by digest.",
        },
        "unsupported_note": (
            "An organization policy statement is owner-issued and has no published shape."
        ),
    },
    "EMS-CTRL-062": {
        "slots": [{"slot_id": "S062_SCHEMA_INVENTORY", "source": _SUPPLIED, "minimum_count": 1}],
        "observation": {
            "reads": "supplied schema and migration inventory with versions",
            "statement": "A supplied inventory of schema versions is read, bound by digest.",
        },
        "unsupported_note": (
            "An application inventory has no published shape; reading repository migration "
            "files instead would change the evidence class."
        ),
    },
    "EMS-CTRL-075": {
        "slots": [{"slot_id": "S075_EMS_SCAN_RECORD", "source": _SUPPLIED, "minimum_count": 1}],
        "observation": {
            "reads": "supplied record of EMS scan runs against the target",
            "statement": "A supplied record of EMS scan runs is read, bound by digest.",
        },
        "unsupported_note": (
            "Only EMS can issue a record of its own scan runs; a fixture cannot stand in for one."
        ),
    },
    "EMS-CTRL-079": {
        "slots": [
            {
                "slot_id": "S079_COMMUNITY_PROFILE",
                "source": "GITHUB_REST_COMMUNITY_PROFILE",
                "minimum_count": 1,
            }
        ],
        "observation": {
            "reads": "files.readme and files.security",
            "statement": "The community profile reply is read for health files.",
        },
        "criterion": {
            "comparison_kind": "ARTIFACT_PRESENT",
            "expected": "present",
            "unruled_thresholds": [],
            "statement": "Health files are observed; a review is a human act and is not read.",
        },
    },
}
