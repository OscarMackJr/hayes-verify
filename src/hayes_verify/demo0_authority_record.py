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
cited source path), `demo0_population_gate.evaluate_authoritative_population`, and
`demo0_component_discovery.discover_all_components`. No field in the composed record is a literal
value except `SCHEMA_VERSION` and the declared `CITED_SOURCE_PATHS` constant (audited by hand, see
below, but every fact *about* each cited path is still measured).

**GC-WR-02 (reader-backed layer): `classify_source_with_activation_record` is this module's
fifth composed function, and the only production producer of activation facts.** It reads an
activation record's git state via `path_git_state` and its committed blob content via
`read_blob_bytes_at` at the resolved HEAD commit -- never from a caller-supplied dict -- closing
15-REVIEW.md's CR-06 residual (T-15-337) at the reader-backed layer, gap-closure plan `15-22`.
`build_authority_record` never calls it: D15-09 records that no published activation record
exists today, so `_source_ledger` and `_discovered_path_classifications` pass no activation
arguments to `classify_from_git_state`, and the `ACTIVATED` partition over the real source
ledger stays empty
(`tests/test_demo0_source_classifier.py::test_the_activated_partition_is_empty_over_the_real_
source_ledger`). The AST guard pinning it, and this module's own internal forwarding, as the
only call sites that may ever supply these facts is
`tests/test_demo0_authority_record.py::test_only_the_reader_backed_resolver_supplies_activation_
facts`.

**CR-05 / GC-WR-01: population authority is blob-only, read by the gate itself, and the record
says so.** D15-01: "Authority *always* comes from the blob. Tree content is recorded as
`CANDIDATE` and never trusted as authority." This builder no longer loads population sources or
decides whether the commit resolved before calling the gate -- gap-closure plan `15-18` moved the
blob read inside `demo0_population_gate.evaluate_authoritative_population` itself, so no
caller-supplied dict (and no caller-supplied `read_mode` label) can ever reach it. This builder
passes only `ems_repository_root=ems_repository_root, commit=ems_identity["commit"]`; the gate
refuses (BLOCKED, `POPULATION_AUTHORITY_UNRESOLVED`) unless `commit` is a full 40-hex object name
whose own blob read succeeds with `read_mode == READ_MODE_BLOB`. `population_gate_result.
read_mode` and `.load_error` are always carried into the record (never dropped), so a reader can
see exactly where a `READY` result's content came from, or exactly what stopped a `BLOCKED` one
from ever reaching the blob (WR-15: a load failure is recorded under its own named `load_error`,
never collapsed into `POPULATION_CATALOG_MALFORMED`). See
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
`::test_a_population_load_failure_is_recorded_under_its_own_load_error` (WR-15, plan 15-16),
`::test_the_writer_refuses_a_schema_invalid_record` (IN-01, plan 15-16),
`::test_the_record_is_reproducible_from_its_named_entry_point` (IN-01, plan 15-16),
`::test_every_component_carries_structured_path_classifications` (IN-04/WR-07, plan 15-16),
`::test_the_dirty_count_unit_is_named` (WR-06, plan 15-16).

**IN-01: the committed record is reproducible from a named entry point.** The venv interpreter
reproduces `generated/demo/demo_0_authority_record.json` with:
`./.venv/Scripts/python.exe -m hayes_verify.demo0_authority_record` -- never a bare `python`
(T-1-28). `write_authority_record` validates against `SCHEMA_PATH` before it ever opens the output
path, so a schema-invalid record can never reach disk (`AuthorityRecordInvalidError`).

**GC-WR-04 items 7-8 / GC-IN-05 / GC-IN-06 (plan 15-24).** `write_authority_record` also refuses
two contradictions the schema cannot express -- see `_semantic_contradictions` -- and writes
atomically (a `.tmp` sibling, `os.replace`d onto the target; a failed write can never truncate the
previously committed record). A build whose authority is unresolved -- an identity
`provider_error`, a schema violation, or a `_semantic_contradictions` refusal -- produces no
record, by design, and `main` exits with the named `EXIT_AUTHORITY_RECORD_INVALID` code and a
one-line stderr message instead of an uncaught traceback.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from datetime import UTC, datetime
from pathlib import Path
from typing import Final

import yaml
from jsonschema import Draft202012Validator

from hayes_verify.demo0_component_discovery import (
    DECLARED_COMPONENTS,
    _walk_files,
    discover_all_components,
)
from hayes_verify.demo0_git_reader import (
    RECORDED_EMS_PIN,
    path_git_state,
    read_blob_bytes_at,
    resolve_head_commit,
    resolve_repository_identity,
)
from hayes_verify.demo0_population_gate import (
    READ_MODE_WORKING_TREE,
    evaluate_authoritative_population,
)
from hayes_verify.demo0_source_classifier import (
    SOURCE_READ_FAILED,
    UNRESOLVED,
    activation_record_path_is_admissible,
    classify_from_git_state,
    eligibility_authority_admission,
)

SCHEMA_VERSION: Final[str] = "1.0.0"

_REPOSITORY_ROOT: Final[Path] = Path(__file__).resolve().parents[2]

# IN-01: named so `write_authority_record` can validate before it ever opens the output path, and
# so `main` below can reproduce the committed record from a named entry point rather than an
# invocation nothing in the tree can repeat.
SCHEMA_PATH: Final[Path] = _REPOSITORY_ROOT / "schemas" / "demo0_authority_record.schema.json"
DEFAULT_OUTPUT_PATH: Final[Path] = (
    _REPOSITORY_ROOT / "generated" / "demo" / "demo_0_authority_record.json"
)

# GC-IN-06: `main`'s named non-zero exit for an unwritable record -- an unresolved-authority build
# (an identity provider_error, a semantic contradiction, or a schema-invalid record) produces no
# file by design, and this is the code it exits with instead of an uncaught traceback.
EXIT_AUTHORITY_RECORD_INVALID: Final[int] = 3


class AuthorityRecordInvalidError(ValueError):
    """Raised by `write_authority_record` -- never swallowed -- when `record` fails validation
    against `SCHEMA_PATH`, or fails one of `_semantic_contradictions`' checks (GC-WR-04 items 7-8).
    IN-01: a schema-invalid record must never reach disk; raising here, before `output_path` is
    ever opened, is what makes that true."""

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


def classify_source_with_activation_record(
    source_path: str, *, activation_record_path: str, repository_root: Path
) -> dict:
    """GC-WR-02's reader-backed closer of 15-REVIEW.md's CR-06 residual (T-15-337): the only
    production producer of activation facts. `published_activation_record` (`demo0_source_
    classifier.py`) is pure and trusts whatever `record` / `record_git_state` its caller supplies
    -- this function is that impure caller, and the only one. It obtains the activation record's
    own git state from `path_git_state`, and its content from the committed blob at the resolved
    HEAD commit (D15-01: authority always comes from the blob, never the working tree) -- never
    from a caller-supplied dict.

    In order:
    1. `source_state = path_git_state(source_path, repository_root=repository_root)`.
    2. If `activation_record_path_is_admissible(activation_record_path, source_path=source_path)`
       (GC2-WR-01, the same helper `published_activation_record` calls at the pure layer, so the
       two layers cannot drift apart -- T-15-403) is `False`, the record is never read at all:
       returns `classify_from_git_state(source_path, source_state)` with no activation arguments.
       This refuses an `activation_record_path` that is not already in canonical form (GC-WR-02/
       WR-08 confinement -- empty, non-`str`, absolute, drive-anchored, UNC-rooted, `..`-escaping,
       or NUL-carrying, plus GC2-WR-01's own backslash/colon/empty-or-dot-segment/trailing-dot-
       or-space/short-name refusals) or names `source_path` itself once letter case is ignored (a
       file cannot be its own activation authority, in any spelling or case) -- refuse, never
       normalise (developer ruling 2026-09-10, verbatim "Refuse, don't normalise (Recommended)",
       `.planning/STATE.md` section Decisions, entry "Round-3 planner choices confirmed"). This
       check runs strictly before step 3 below, so a refused path is never separately measured.
    3. Otherwise `record_state = path_git_state(activation_record_path,
       repository_root=repository_root)` -- the record's own measured git state.
    4. `head = resolve_head_commit(repository_root=repository_root)`. The record's content stays
       `None` unless `head["commit"]` resolved and `read_blob_bytes_at(head["commit"],
       activation_record_path, repository_root=repository_root)` returns bytes that `json.loads`
       parses into a `dict`. A malformed or non-JSON blob (`ValueError`, which
       `json.JSONDecodeError` subclasses, or `UnicodeDecodeError`) is caught into `None` --
       never raised, and never read as an empty-but-valid record.
    5. Returns `classify_from_git_state(source_path, source_state,
       activation_record=<dict or None>, activation_record_git_state=record_state)`.

    `build_authority_record` never calls this function: D15-09 records that no published
    activation record exists today, so the `ACTIVATED` partition over the real source ledger
    stays empty regardless. `tests/test_demo0_authority_record.py` names the three behavioural
    tests: `::test_the_reader_backed_resolver_activates_only_a_committed_record_bound_to_the_
    source`, `::test_the_reader_backed_resolver_refuses_a_self_naming_absent_or_escaping_record_
    path`, and `::test_the_reader_backed_resolver_never_raises_a_candidate_row_d15_19` (D15-19
    re-verified through this resolver)."""
    source_state = path_git_state(source_path, repository_root=repository_root)

    if not activation_record_path_is_admissible(
        activation_record_path, source_path=source_path
    ):
        return classify_from_git_state(source_path, source_state)

    record_state = path_git_state(activation_record_path, repository_root=repository_root)

    head = resolve_head_commit(repository_root=repository_root)
    activation_record: dict | None = None
    if head["commit"] is not None:
        blob = read_blob_bytes_at(
            head["commit"], activation_record_path, repository_root=repository_root
        )
        if blob is not None:
            try:
                parsed = json.loads(blob)
            except (ValueError, UnicodeDecodeError):
                parsed = None
            if isinstance(parsed, dict):
                activation_record = parsed

    return classify_from_git_state(
        source_path,
        source_state,
        activation_record=activation_record,
        activation_record_git_state=record_state,
    )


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


def _discovered_path_classifications(
    discovered_paths: tuple[str, ...], *, repository_root: Path
) -> list[dict]:
    """IN-04 / WR-07 (directory half): every discovered path, classified **file by file** -- a
    discovered directory (component 5's `src/hayes_verify/evaluator_families`) is expanded to
    every file beneath it, sorted, excluding any path with a `__pycache__` segment (bytecode
    caches are build output, not source, and were never meant to be classified). `ls-files
    --error-unmatch` succeeds for a directory if any file beneath it is tracked, so a partially-
    tracked directory has no single git state to report (plan `15-10`'s own `PATH_IS_DIRECTORY`
    refusal) -- this is the structured field a Phase 16 consumer reads instead of parsing prose.
    A discovered path that is a plain file is classified directly, with no expansion. Every file
    -- whether directly discovered or expanded from a directory -- is classified through the same
    `path_git_state` + `classify_from_git_state` pair, and the returned dicts (`{"path",
    "classification", "reason"}`) are sorted by `path`.

    GC2-WR-03: a directory is expanded with `_walk_files` (`os.walk` with a re-raising `onerror`,
    copied unmodified from `demo0_component_discovery`), never `rglob` -- `rglob` silently
    swallows a `PermissionError` walking an unreadable subdirectory on this platform, which would
    otherwise narrow the result to whatever happened to be readable and read as fully published.
    When the walk raises `OSError` (a denied subdirectory anywhere beneath the discovered
    directory, or the directory itself vanishing between the `is_dir` check and the walk), the
    directory contributes exactly one entry for itself: `UNRESOLVED` / `SOURCE_READ_FAILED`. No
    file entry is emitted for that directory -- a partial enumeration must never read as
    complete. `tests/test_demo0_authority_record.py::
    test_an_unreadable_subdirectory_leaves_a_discovered_directory_unresolved_not_narrowed`."""
    file_paths: list[str] = []
    entries: list[dict] = []
    for rel_path in discovered_paths:
        full_path = Path(repository_root) / rel_path
        if full_path.is_dir():
            try:
                walked = _walk_files(full_path)
            except OSError:
                entries.append(
                    {
                        "path": rel_path,
                        "classification": UNRESOLVED,
                        "reason": SOURCE_READ_FAILED,
                    }
                )
                continue
            for candidate in walked:
                if "__pycache__" in candidate.parts:
                    continue
                candidate_rel = str(candidate.relative_to(repository_root)).replace("\\", "/")
                file_paths.append(candidate_rel)
        else:
            file_paths.append(rel_path)

    for file_path in sorted(file_paths):
        git_state = path_git_state(file_path, repository_root=repository_root)
        classified = classify_from_git_state(file_path, git_state)
        entries.append(
            {
                "path": file_path,
                "classification": classified["classification"],
                "reason": classified["reason"],
            }
        )
    return sorted(entries, key=lambda entry: entry["path"])


def _component_git_tracking_note(classifications: list[dict]) -> str:
    """Orchestrator finding A, made executable: `discover_all_components` is a pure filesystem
    search and is deliberately git-unaware (15-COMPONENT-INVENTORY.md's own disclosure), so a
    `found` component whose discovered path is not actually committed would otherwise read as
    published. Derives its prose from the SAME `discovered_path_classifications` list
    `_component_inventory` composes onto the row (plan 15-16) -- never re-derived independently --
    so the free-text note and the structured field can never diverge. Returns an empty string (no
    note added) when every classified entry is `PUBLISHED`, so the unaffected rows' `notes` are
    untouched, exactly as before."""
    fragments: list[str] = []
    for entry in classifications:
        if entry["classification"] != "PUBLISHED":
            fragments.append(
                f"{entry['path']}: {entry['classification']} ({entry['reason']}, via "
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
    `_component_git_tracking_note`). IN-04 / WR-07: every row also carries
    `discovered_path_classifications` -- the same file-by-file list `_component_git_tracking_note`
    derives its prose from, so the two can never diverge."""
    discovery = discover_all_components(repository_root=hayes_repository_root)
    rows: list[dict] = []
    for component in discovery["components"]:
        declaration = _DECLARATION_BY_SPEC_ITEM[component["spec_item"]]
        classifications = _discovered_path_classifications(
            component["discovered_paths"], repository_root=hayes_repository_root
        )
        git_note = _component_git_tracking_note(classifications)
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
                "discovered_path_classifications": classifications,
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

    # GC-WR-01 (residual of CR-05): the gate performs its own blob read now -- this builder no
    # longer loads population sources at all, and no longer decides whether a commit resolved
    # before calling the gate. `evaluate_authoritative_population` validates `commit` itself (an
    # unresolved commit is `None`, which fails its own full-40-hex-object-name check) and reads
    # the blob through its own `load_population_sources` call, so no working-tree (CANDIDATE)
    # read can ever reach it labelled as authority.
    population_gate_result = evaluate_authoritative_population(
        ems_repository_root=ems_repository_root, commit=ems_identity["commit"]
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
            "dirty_path_count_unit": ems_identity["dirty_path_count_unit"],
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


def _semantic_contradictions(record: dict) -> list[str]:
    """GC-WR-04 items 7-8: the two cross-field contradictions the schema cannot express (a
    `pattern`/`const`/`enum` leaf can only look at one field's own shape, or bind sibling
    properties inside one object -- it cannot compare one field's value against a computation over
    two others). Returns every contradiction found, in this fixed order, so a caller that raises on
    the first one is always naming the same contradiction for the same input:

    - `ems.commit_drift_from_pin` must equal `ems.resolved_commit != ems.recorded_pin` whenever
      both commits are strings (item 7).
    - `ems.dirty_path_count_filtered` must never exceed `ems.dirty_path_count_raw` whenever both
      are ints (item 8).

    Called by `write_authority_record` after schema validation and before any file is opened, so
    neither contradiction can ever reach disk. Proved non-vacuous by
    `tests/test_demo0_authority_record.py::test_the_writer_refuses_a_drift_flag_that_contradicts_
    the_two_commits`, `::test_the_writer_refuses_a_filtered_dirty_count_above_the_raw_count`, and
    the positive control `::test_the_committed_record_carries_no_semantic_contradiction`."""
    problems: list[str] = []
    ems = record.get("ems", {})

    resolved_commit = ems.get("resolved_commit")
    recorded_pin = ems.get("recorded_pin")
    drift_flag = ems.get("commit_drift_from_pin")
    if (
        isinstance(resolved_commit, str)
        and isinstance(recorded_pin, str)
        and isinstance(drift_flag, bool)
    ):
        expected_drift = resolved_commit != recorded_pin
        if drift_flag != expected_drift:
            problems.append(
                "ems.commit_drift_from_pin "
                f"({drift_flag}) disagrees with resolved_commit != recorded_pin "
                f"({expected_drift})"
            )

    dirty_raw = ems.get("dirty_path_count_raw")
    dirty_filtered = ems.get("dirty_path_count_filtered")
    both_counts_are_ints = isinstance(dirty_raw, int) and isinstance(dirty_filtered, int)
    if both_counts_are_ints and dirty_filtered > dirty_raw:
        problems.append(
            "ems.dirty_path_count_filtered "
            f"({dirty_filtered}) exceeds ems.dirty_path_count_raw ({dirty_raw})"
        )

    return problems


def write_authority_record(record: dict, *, output_path: Path) -> None:
    """Write `record` to `output_path`, creating the parent directory if needed. `indent=2`,
    `sort_keys=False` (preserve `build_authority_record`'s own composed order, which mirrors the
    schema's own field order), `ensure_ascii=False`, trailing newline -- matching the sibling
    `generated/aa4/*.json` files' own formatting. Every collection in `record` is already sorted
    deterministically by `build_authority_record`; this function performs no reordering of its
    own.

    Three guards run before any byte reaches `output_path`, in this order: (1) IN-01 -- `record`
    is validated against `SCHEMA_PATH`, raising `AuthorityRecordInvalidError` naming the first
    error's `json_path` and message (sorted the same way
    `tests/test_demo0_authority_record.py`'s own validation test does) on failure; (2) GC-WR-04
    items 7-8 -- `_semantic_contradictions(record)` is checked, raising
    `AuthorityRecordInvalidError` naming the first contradiction on failure; (3) GC-IN-05 -- the
    write itself is atomic: the record is written to `output_path` with a `.tmp` suffix appended,
    flushed and closed, then `os.replace`d onto `output_path`. On any exception during the write,
    the `.tmp` file is unlinked (a missing temp file is not itself an error) and the exception is
    re-raised -- the previously committed record at `output_path` is never opened for writing and
    so can never be truncated or left partial by a failed write.
    `tests/test_demo0_authority_record.py::test_the_writer_refuses_a_schema_invalid_record`,
    `::test_the_writer_refuses_a_drift_flag_that_contradicts_the_two_commits`,
    `::test_the_writer_refuses_a_filtered_dirty_count_above_the_raw_count`, and
    `::test_an_interrupted_write_leaves_the_previous_record_intact` name each guard."""
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    validator = Draft202012Validator(schema)
    errors = sorted(validator.iter_errors(record), key=lambda e: list(e.path))
    if errors:
        first = errors[0]
        raise AuthorityRecordInvalidError(f"{first.json_path}: {first.message}")

    contradictions = _semantic_contradictions(record)
    if contradictions:
        raise AuthorityRecordInvalidError(contradictions[0])

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = output_path.with_name(output_path.name + ".tmp")
    try:
        with tmp_path.open("w", encoding="utf-8", newline="\n") as fh:
            json.dump(record, fh, indent=2, sort_keys=False, ensure_ascii=False)
            fh.write("\n")
        os.replace(tmp_path, output_path)
    except BaseException:
        try:
            tmp_path.unlink()
        except FileNotFoundError:
            pass
        raise


def main(argv: list[str] | None = None) -> int:
    """IN-01's named entry point: reproduces the committed record from code, rather than from an
    invocation nothing in the tree can repeat. Builds against this repository
    (`_REPOSITORY_ROOT`) and its sibling `../ems`, then writes through `write_authority_record` --
    so a schema-invalid build refuses here too, never silently overwriting the committed record
    with something that would not itself validate. `--output` defaults to `DEFAULT_OUTPUT_PATH`.
    Reproduction command (the venv interpreter, never a bare `python`, T-1-28):
    `./.venv/Scripts/python.exe -m hayes_verify.demo0_authority_record`.

    GC-IN-06: a build whose authority is unresolved -- an identity `provider_error`, a schema
    violation, or one of `_semantic_contradictions`' two refusals -- produces no record, by
    design. `write_authority_record` raising `AuthorityRecordInvalidError` is caught here rather
    than propagating as an uncaught traceback: the first error is printed to stderr as a single
    named line, and this function returns `EXIT_AUTHORITY_RECORD_INVALID` instead of raising.
    Every other exception (a genuine bug, not a legitimate refusal) still propagates uncaught."""
    parser = argparse.ArgumentParser(
        description="Build and write generated/demo/demo_0_authority_record.json."
    )
    parser.add_argument(
        "--output",
        default=None,
        help="Output path (default: generated/demo/demo_0_authority_record.json).",
    )
    args = parser.parse_args(argv)
    output_path = Path(args.output) if args.output is not None else DEFAULT_OUTPUT_PATH

    record = build_authority_record(
        hayes_repository_root=_REPOSITORY_ROOT,
        ems_repository_root=_REPOSITORY_ROOT.parent / "ems",
    )
    try:
        write_authority_record(record, output_path=output_path)
    except AuthorityRecordInvalidError as exc:
        print(f"AuthorityRecordInvalidError: {exc}", file=sys.stderr)
        return EXIT_AUTHORITY_RECORD_INVALID
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
