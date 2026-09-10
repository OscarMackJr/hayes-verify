"""Compose the four `demo0_*` modules' outputs into D15-13's standalone precursor record.

**This is `demo_0_authority_record.json` -- D15-13's precursor, not `demo_0_summary.json`.**
`demo_0_summary.json` does not exist yet; Phase 19 builds it fresh from this record. The two are
kept distinct because OUT-03 requires *"a check proves no field was left at its template
default"* -- a partially-populated summary sitting in the tree for four phases (this phase through
Phase 18) is precisely the placeholder state OUT-03 exists to forbid. This record is instead
*complete and self-contained at phase close*: every field in it is a measured value, produced by
running the four modules below against the live tree, never hand-typed into the JSON file itself.

**Every field is composed, never transcribed.** `build_authority_record` calls
`demo0_git_reader.resolve_repository_identity` (twice, once per repository root),
`demo0_source_classifier.classify_from_git_state` / `eligibility_authority_admission` (once per
cited source path), `demo0_population_gate.load_population_sources` /
`evaluate_authoritative_population`, and `demo0_component_discovery.discover_all_components`. No
field in the composed record is a literal value except `SCHEMA_VERSION` and the declared
`CITED_SOURCE_PATHS` constant (audited by hand, see below, but every fact *about* each cited path
is still measured).

**CR-05: population authority is blob-only, and the record says so.** D15-01: "Authority *always*
comes from the blob. Tree content is recorded as `CANDIDATE` and never trusted as authority."
`load_population_sources` is called only when the EMS commit actually resolved -- an unresolved
commit has no blob to read at all -- and every population result, resolved or not, is passed
through `demo0_population_gate.evaluate_authoritative_population`, which refuses (BLOCKED,
`POPULATION_AUTHORITY_UNRESOLVED`) unless the sources it was handed both exist and carry
`read_mode == READ_MODE_BLOB`. `population_gate_result.read_mode` and `.load_error` are always
carried into the record (never dropped), so a reader can see exactly where a `READY` result's
content came from, or exactly what stopped a `BLOCKED` one from ever reaching the blob (WR-15: a
load failure is recorded under its own named `load_error`, never collapsed into
`POPULATION_CATALOG_MALFORMED`). See
`tests/test_demo0_authority_record.py::test_an_unresolved_ems_commit_blocks_the_population_gate`,
`::test_a_population_load_failure_is_recorded_under_its_own_load_error`, and
`tests/test_demo0_population_gate.py::test_a_non_blob_population_read_is_never_authority`.

**Two fields carry a recorded governance decision, not merely a git fact.** `ems.tag_command`
records the literal `describe`-based command D15-18 ruled must produce `latest_tag` -- "most recent
tag reachable from HEAD", not "most recently created tag anywhere in the ref namespace" -- so the
record is self-describing rather than resting on prose alone. `ems.authoritative_dirty_path_count_
field` names which of `dirty_path_count_raw` / `dirty_path_count_filtered` is authoritative (the
Claude's-Discretion ruling that both numbers must be recorded, with a named choice), even though
both numbers are always present so a reader can see what the choice excluded.

**Volatility.** `../ems` is a live sibling worktree; its commit, branch, tag and dirty counts all
change without notice. This module writes the artifact once, from a live measurement -- it does
not attempt to freeze `../ems`'s state, and nothing in this module or its test suite asserts that
a *fresh* measurement will equal the *committed* one (see `tests/test_demo0_authority_record.py`'s
key-structure-only comparison).

`tests/test_demo0_authority_record.py` names the gate for each control:
`::test_the_committed_record_validates_against_the_committed_schema`,
`::test_no_required_field_is_a_placeholder`,
`::test_the_drift_field_agrees_with_the_records_own_two_commits`,
`::test_both_dirty_counts_are_present_and_the_authoritative_one_is_named`,
`::test_every_ledger_rows_admission_agrees_with_its_own_classification`,
`::test_the_component_inventory_carries_seventeen_rows_one_per_spec_item`,
`::test_the_record_agrees_with_the_written_component_inventory_document`,
`::test_a_freshly_built_record_has_the_same_key_structure_as_the_committed_one`,
`::test_every_collection_in_the_record_is_deterministically_ordered`,
`::test_an_unresolved_ems_commit_blocks_the_population_gate` (CR-05, gap-closure plan 15-16),
`::test_a_population_load_failure_is_recorded_under_its_own_load_error` (WR-15, plan 15-16).
"""

from __future__ import annotations

import json
from datetime import UTC, datetime
from pathlib import Path
from typing import Final

import yaml

from hayes_verify.demo0_component_discovery import DECLARED_COMPONENTS, discover_all_components
from hayes_verify.demo0_git_reader import (
    RECORDED_EMS_PIN,
    path_git_state,
    resolve_repository_identity,
)
from hayes_verify.demo0_population_gate import (
    READ_MODE_WORKING_TREE,
    evaluate_authoritative_population,
    load_population_sources,
)
from hayes_verify.demo0_source_classifier import (
    classify_from_git_state,
    eligibility_authority_admission,
)

SCHEMA_VERSION: Final[str] = "1.0.0"

# The eleven (repository, path) pairs this phase's reconciliation cites, hand-typed from
# CONTEXT.md's own measured "EMS-side sources, with their measured publication state" list plus
# the two Hayes-side registry paths CONTEXT.md measures. Declared by hand -- not globbed -- so the
# ledger's population is a declaration a reader can audit against CONTEXT.md rather than whatever
# happened to be on disk at build time.
CITED_SOURCE_PATHS: Final[tuple[tuple[str, str], ...]] = (
    ("ems", "registry/control_catalog.yaml"),
    ("ems", "registry/wave2d/scope.json"),
    ("ems", "registry/control_scope_registry.yaml"),
    ("ems", "registry/archive_assessment_applicability_authority.json"),
    ("ems", "registry/adjudication_rules.json"),
    ("ems", "registry/policy_decisions.json"),
    ("ems", "registry/real_repository_onboarding_pilot_authority.json"),
    ("ems", "registry/real_repository_onboarding_pilot_execution_prerequisites.json"),
    ("ems", "config/license_compliance_policy.draft.yaml"),
    ("hayes-verify", "registry/wave2d_evaluator_registry_v1_5.json"),
    ("hayes-verify", "registry/wave2d_evaluator_registry_v1_8_draft.json"),
)

# The three cited paths this repository's own measurement shows carry a *file-level* declared
# status cheap to read -- D15-06's content_declared_status, kept strictly separate from git-derived
# `classification`. control_catalog.yaml and control_scope_registry.yaml declare their status
# per-control, not per-file (measurably a row-level field); both are read here only because, at
# this measurement, every one of their 80 rows agrees on a single value, so a file-level rollup is
# a real answer rather than an assumption. wave2d/scope.json's `status` is genuinely file-level.
_CATALOG_PATH: Final[str] = "registry/control_catalog.yaml"
_SCOPE_REGISTRY_PATH: Final[str] = "registry/control_scope_registry.yaml"
_WAVE2D_SCOPE_PATH: Final[str] = "registry/wave2d/scope.json"


def _uniform_control_classification_status(parsed: object) -> str | None:
    """`None` unless `parsed["controls"]` is a non-empty list of dicts whose `classification_
    status` values are all identical, in which case that one value is returned. Never averages,
    guesses, or picks a majority -- a non-uniform set has no single file-level answer and must
    return `None`, the same "real answer" `content_declared_status` reserves for a source that
    carries no declared status at all."""
    if not isinstance(parsed, dict):
        return None
    controls = parsed.get("controls")
    if not isinstance(controls, list) or not controls:
        return None
    statuses = {
        entry.get("classification_status")
        for entry in controls
        if isinstance(entry, dict)
    }
    if len(statuses) == 1:
        value = next(iter(statuses))
        return value if isinstance(value, str) else None
    return None


def _content_declared_status(
    path: str, repository: str, *, hayes_repository_root: Path, ems_repository_root: Path
) -> str | None:
    """The source's own declared status, read directly from the working tree (matching this
    ledger row's own `read_mode: working_tree`) -- `None` where the source carries no declared
    status, which is a real answer, not a missing one (D15-06)."""
    root = ems_repository_root if repository == "ems" else hayes_repository_root
    full_path = Path(root) / path
    try:
        text = full_path.read_text(encoding="utf-8")
    except OSError:
        return None

    if path == _CATALOG_PATH:
        try:
            parsed = yaml.safe_load(text)
        except yaml.YAMLError:
            return None
        return _uniform_control_classification_status(parsed)

    if path == _SCOPE_REGISTRY_PATH:
        try:
            parsed = yaml.safe_load(text)
        except yaml.YAMLError:
            return None
        return _uniform_control_classification_status(parsed)

    if path == _WAVE2D_SCOPE_PATH:
        try:
            parsed = json.loads(text)
        except json.JSONDecodeError:
            return None
        if not isinstance(parsed, dict):
            return None
        value = parsed.get("status")
        return value if isinstance(value, str) else None

    return None


def _source_ledger(*, hayes_repository_root: Path, ems_repository_root: Path) -> list[dict]:
    """One row per `CITED_SOURCE_PATHS` entry, in that constant's own order (T-15-64's
    deterministic-ordering requirement) -- built from `path_git_state`, `classify_from_git_state`
    and `eligibility_authority_admission`, exactly as the plan's `<interfaces>` block specifies."""
    rows: list[dict] = []
    for repository, path in CITED_SOURCE_PATHS:
        root = ems_repository_root if repository == "ems" else hayes_repository_root
        git_state = path_git_state(path, repository_root=root)
        classified = classify_from_git_state(path, git_state)
        admission = eligibility_authority_admission(
            classified["classification"], source_path=path
        )
        rows.append(
            {
                "path": path,
                "repository": repository,
                "classification": classified["classification"],
                "classification_reason": classified["reason"],
                "content_declared_status": _content_declared_status(
                    path,
                    repository,
                    hayes_repository_root=hayes_repository_root,
                    ems_repository_root=ems_repository_root,
                ),
                "read_mode": READ_MODE_WORKING_TREE,
                "authority_admitted": admission["admitted"],
                "authority_refusal_reason": admission["refusal_reason"],
            }
        )
    return rows


_DECLARATION_BY_SPEC_ITEM: Final[dict[int, object]] = {
    declaration.spec_item: declaration for declaration in DECLARED_COMPONENTS
}


def _component_git_tracking_note(
    discovered_paths: tuple[str, ...], *, repository_root: Path
) -> str:
    """Orchestrator finding A, made executable: `discover_all_components` is a pure filesystem
    search and is deliberately git-unaware (15-COMPONENT-INVENTORY.md's own disclosure), so a
    `found` component whose discovered path is not actually committed would otherwise read as
    published. This function reuses the *existing* reader and classifier -- `path_git_state` /
    `classify_from_git_state` from plans `15-01`/`15-02` -- rather than re-deriving tracked/
    untracked logic here, and returns an empty string (no note added) when every discovered path
    classifies `PUBLISHED`, so the 14 unaffected rows' `notes` are untouched."""
    fragments: list[str] = []
    for rel_path in discovered_paths:
        git_state = path_git_state(rel_path, repository_root=repository_root)
        classified = classify_from_git_state(rel_path, git_state)
        if classified["classification"] != "PUBLISHED":
            fragments.append(
                f"{rel_path}: {classified['classification']} ({classified['reason']}, via "
                "demo0_git_reader.path_git_state + demo0_source_classifier.classify_from_git_state)"
            )
    if not fragments:
        return ""
    return "Git tracking status of discovered path(s), not committed/published: " + "; ".join(
        fragments
    ) + "."


def _component_inventory(*, hayes_repository_root: Path) -> list[dict]:
    """`discover_all_components`'s 17 results, mapped to the schema's field names and sorted by
    `spec_item` (T-15-64). `signature_kind` and the declaration's own `notes` come from
    `DECLARED_COMPONENTS` (this module never re-derives them); a git-tracking note is appended to
    `notes` only when this component's discovered path(s) are not `PUBLISHED` (see
    `_component_git_tracking_note`)."""
    discovery = discover_all_components(repository_root=hayes_repository_root)
    rows: list[dict] = []
    for component in discovery["components"]:
        declaration = _DECLARATION_BY_SPEC_ITEM[component["spec_item"]]
        git_note = _component_git_tracking_note(
            component["discovered_paths"], repository_root=hayes_repository_root
        )
        base_notes = declaration.notes
        notes = f"{base_notes} {git_note}".strip() if base_notes else git_note
        rows.append(
            {
                "spec_item": component["spec_item"],
                "spec_phrase": component["spec_phrase"],
                "signature_kind": declaration.signature_kind,
                "status": component["status"],
                "declared_paths": list(component["declared_paths"]),
                "discovered_paths": sorted(component["discovered_paths"]),
                "search_error": component["search_error"],
                "notes": notes,
            }
        )
    return sorted(rows, key=lambda row: row["spec_item"])


def build_authority_record(*, hayes_repository_root: Path, ems_repository_root: Path) -> dict:
    """Pure composition over the four `demo0_*` modules -- no literal values except
    `SCHEMA_VERSION` and the declared constants above. See the module docstring for what each
    field is composed from."""
    hayes_identity = resolve_repository_identity(repository_root=hayes_repository_root)
    ems_identity = resolve_repository_identity(
        repository_root=ems_repository_root, recorded_pin=RECORDED_EMS_PIN
    )

    # CR-05: sources are loaded only when the EMS commit actually resolved -- an unresolved commit
    # has no blob to read at all, and `evaluate_authoritative_population` must never be handed a
    # working-tree (CANDIDATE) read to silently promote to authority. When the commit did resolve,
    # `load_population_sources` always reads the blob (never the working tree), so the population
    # gate's own authority check is the backstop for a defect here, not the primary control.
    population_sources = None
    if ems_identity["commit"] is not None:
        population_sources = load_population_sources(
            ems_repository_root=ems_repository_root, commit=ems_identity["commit"]
        )
    population_gate_result = evaluate_authoritative_population(
        population_sources, commit=ems_identity["commit"]
    )

    return {
        "schema_version": SCHEMA_VERSION,
        "generated_at_utc": datetime.now(UTC).isoformat(),
        "hayes_verify": {
            "commit": hayes_identity["commit"],
            "branch": hayes_identity["branch"],
            "provider_error": hayes_identity["provider_error"],
        },
        "ems": {
            "resolved_commit": ems_identity["commit"],
            "recorded_pin": ems_identity["recorded_pin"],
            "commit_drift_from_pin": ems_identity["commit_drift_from_pin"],
            "branch": ems_identity["branch"],
            "latest_tag": ems_identity["latest_tag"],
            "tag_command": ems_identity["tag_command"],
            "dirty_path_count_raw": ems_identity["dirty_path_count_raw"],
            "dirty_path_count_filtered": ems_identity["dirty_path_count_filtered"],
            "filtered_path_patterns": sorted(ems_identity["filtered_path_patterns"]),
            "authoritative_dirty_path_count_field": ems_identity[
                "authoritative_dirty_path_count_field"
            ],
            "provider_error": ems_identity["provider_error"],
        },
        "source_ledger": _source_ledger(
            hayes_repository_root=hayes_repository_root,
            ems_repository_root=ems_repository_root,
        ),
        "population_gate_result": {
            "DEMO_0_STATUS": population_gate_result["DEMO_0_STATUS"],
            "BLOCKING_REASON": population_gate_result["BLOCKING_REASON"],
            "EXPECTED_CONTROL_COUNT": population_gate_result["EXPECTED_CONTROL_COUNT"],
            "DISCOVERED_CONTROL_COUNT": population_gate_result["DISCOVERED_CONTROL_COUNT"],
            "UNIQUE_CONTROL_IDS": population_gate_result["UNIQUE_CONTROL_IDS"],
            "EMS_CTRL_001_PRESENT": population_gate_result["EMS_CTRL_001_PRESENT"],
            "EMS_CTRL_080_PRESENT": population_gate_result["EMS_CTRL_080_PRESENT"],
            "MISSING_CONTROL_IDS": sorted(population_gate_result["MISSING_CONTROL_IDS"]),
            "DUPLICATE_CONTROL_IDS": sorted(population_gate_result["DUPLICATE_CONTROL_IDS"]),
            "CORROBORATOR_DECLARED_COUNT": population_gate_result["CORROBORATOR_DECLARED_COUNT"],
            "VALIDATED_CONTROL_IDS": sorted(population_gate_result["VALIDATED_CONTROL_IDS"]),
            "read_mode": population_gate_result["read_mode"],
            "load_error": population_gate_result["load_error"],
        },
        "component_inventory": _component_inventory(hayes_repository_root=hayes_repository_root),
    }


def write_authority_record(record: dict, *, output_path: Path) -> None:
    """Write `record` to `output_path`, creating the parent directory if needed. `indent=2`,
    `sort_keys=False` (preserve `build_authority_record`'s own composed order, which mirrors the
    schema's own field order), `ensure_ascii=False`, trailing newline -- matching the sibling
    `generated/aa4/*.json` files' own formatting. Every collection in `record` is already sorted
    deterministically by `build_authority_record`; this function performs no reordering of its
    own."""
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8", newline="\n") as fh:
        json.dump(record, fh, indent=2, sort_keys=False, ensure_ascii=False)
        fh.write("\n")
