"""Build `docs/demo/DEMO_0_CURRENT_CAPABILITY_RECONCILIATION.md`, the fifteen-section human
-readable report the spec's own section 13 names (Phase 19 plans 19-01/19-05, OUT-01, OUT-02).

This module owns every table, heading and number in the report: the fifteen section headings are
parsed from the spec text rather than retyped (D19-01), and every quantitative claim carries an
inline citation naming the artifact and JSON pointer it was read from (D19-03). Authored prose is
confined to three narrative regions merged from `docs/demo/DEMO_0_REPORT_NARRATIVE.json` at build
time (D19-02); the committed report is a pure build output, never hand-edited between rebuilds.

Plan 19-05 completes the report: every section body, an artifact inventory settling OUT-01's
deviation clause, and a citation resolver (`resolve_citation`/`claim_mismatches`) that catches a
printed value drifting from its source and a digit typed outside a generated region
(`text_outside_generated_regions`).

Reproduction command (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m hayes_verify.demo0_report
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path
from typing import Final

from jsonschema import Draft202012Validator

from hayes_verify.demo0_execution_path_reconciliation import SPEC_PATH
from hayes_verify.demo0_summary import (
    RULING_VOCABULARY,
    VOLATILE_FIELD_POINTERS,
)
from hayes_verify.demo0_summary import SCHEMA_PATH as SUMMARY_SCHEMA_PATH
from hayes_verify.demo0_summary import _semantic_contradictions as summary_semantic_contradictions

SCHEMA_VERSION: Final[str] = "1.0.0"

_REPOSITORY_ROOT: Final[Path] = Path(__file__).resolve().parents[2]
REPORT_PATH: Final[Path] = (
    _REPOSITORY_ROOT / "docs" / "demo" / "DEMO_0_CURRENT_CAPABILITY_RECONCILIATION.md"
)
REPORT_PATH_RELATIVE: Final[str] = REPORT_PATH.relative_to(_REPOSITORY_ROOT).as_posix()
NARRATIVE_PATH: Final[Path] = _REPOSITORY_ROOT / "docs" / "demo" / "DEMO_0_REPORT_NARRATIVE.json"
DEFAULT_SUMMARY_PATH: Final[Path] = (
    _REPOSITORY_ROOT / "generated" / "demo" / "demo_0_summary.json"
)

CITABLE_ARTIFACT_DIR: Final[str] = "generated/demo"

_SUMMARY_FILENAME: Final[str] = "demo_0_summary.json"
_AUTHORITY_RECORD_FILENAME: Final[str] = "demo_0_authority_record.json"
_MATRIX_FILENAME: Final[str] = "demo_0_control_support_matrix.json"
_EXEC_RECON_FILENAME: Final[str] = "demo_0_execution_path_reconciliation.json"
_EXTERNAL_TARGET_FILENAME: Final[str] = "demo_0_external_target_criteria.json"
_REUSE_MATRIX_FILENAME: Final[str] = "demo_0_component_reuse_matrix.json"
_GAP_MATRIX_FILENAME: Final[str] = "demo_0_runtime_gap_matrix.json"

EXIT_REPORT_INVALID: Final[int] = 3
EXIT_REPORT_REFUSED: Final[int] = 6

CITATION_OUTSIDE_CITABLE_DIR: Final[str] = "CITATION_OUTSIDE_CITABLE_DIR"
# Plan 19-11 (CR-01, T-19-35): a citation's path half is judged as text with '/' as its only
# separator, so any backslash is refused outright, whatever an operating system would also treat
# as a separator there.
CITATION_FORBIDDEN_PATH_CHARACTERS: Final[tuple[str, ...]] = ("\\",)
ARTIFACT_INVENTORY_UNDECLARED: Final[str] = "ARTIFACT_INVENTORY_UNDECLARED"
ARTIFACT_INVENTORY_ABSENT: Final[str] = "ARTIFACT_INVENTORY_ABSENT"
NARRATIVE_BLOCK_EMPTY: Final[str] = "NARRATIVE_BLOCK_EMPTY"

# Plan 19-06 (TEST-02, T-19-38): the summary copy's own four defect classes, distinct from a
# narrative defect -- reusing `demo0_summary.SCHEMA_PATH` and `_semantic_contradictions` rather
# than retyping either check.
SUMMARY_MISSING: Final[str] = "SUMMARY_MISSING"
SUMMARY_UNPARSEABLE: Final[str] = "SUMMARY_UNPARSEABLE"
SUMMARY_SCHEMA_INVALID: Final[str] = "SUMMARY_SCHEMA_INVALID"
SUMMARY_SEMANTICALLY_CONTRADICTORY: Final[str] = "SUMMARY_SEMANTICALLY_CONTRADICTORY"


class Demo0ReportRefusedError(ValueError):
    """Raised when the spec text, the summary, an artifact, or the narrative source cannot be
    read as expected."""


class Demo0ReportInvalidError(ValueError):
    """Raised when the built report fails one of this module's own semantic self-checks: an
    unresolved claim, a digit outside a generated region, or more than one artifact-inventory
    subsection."""


# ---------------------------------------------------------------------------------------------
# A. Spec section 13's report section list and output-path list, parsed rather than retyped
#    (D19-01).
# ---------------------------------------------------------------------------------------------

_REPORT_LIST_MARKER: Final[str] = "Human-readable report containing:"
_NUMBERED_ITEM_PATTERN: Final[re.Pattern[str]] = re.compile(r"^(\d+)\.\s+(.+?)[;.]$")
_CREATE_BLOCK_MARKER: Final[str] = "Create:"
_FENCE_MARKER: Final[str] = "```"


def parse_report_section_titles(spec_text: str) -> tuple[tuple[int, str], ...]:
    """Reads the numbered list following spec section 13's `"Human-readable report containing:"`
    marker. Refuses -- `Demo0ReportRefusedError` -- on no list found, or non-contiguous ordinals
    starting from 1. A count other than fifteen is not refused here: that is a finding for a
    later plan's own test, not a literal this function enforces."""
    lines = spec_text.splitlines()
    marker_index = next(
        (index for index, line in enumerate(lines) if line.strip() == _REPORT_LIST_MARKER), None
    )
    if marker_index is None:
        raise Demo0ReportRefusedError(
            f"section_13: marker {_REPORT_LIST_MARKER!r} not found in spec text"
        )

    index = marker_index + 1
    while index < len(lines) and not lines[index].strip():
        index += 1

    items: list[tuple[int, str]] = []
    expected_ordinal = 1
    while index < len(lines):
        match = _NUMBERED_ITEM_PATTERN.match(lines[index].strip())
        if not match:
            break
        found_ordinal = int(match.group(1))
        if found_ordinal != expected_ordinal:
            raise Demo0ReportRefusedError(
                f"section_13: non-contiguous ordinal {found_ordinal} "
                f"(expected {expected_ordinal})"
            )
        items.append((expected_ordinal, match.group(2)))
        expected_ordinal += 1
        index += 1

    if not items:
        raise Demo0ReportRefusedError("section_13: no numbered report-section items found")
    return tuple(items)


def parse_spec_output_paths(spec_text: str) -> frozenset[str]:
    """Reads the fenced path list following spec section 13's `"Create:"` marker (spec lines
    317-325). Refuses on no marker, no fenced block, or an empty path list -- the same
    fail-closed discipline `parse_report_section_titles` uses for the adjacent numbered list."""
    lines = spec_text.splitlines()
    marker_index = next(
        (index for index, line in enumerate(lines) if line.strip() == _CREATE_BLOCK_MARKER), None
    )
    if marker_index is None:
        raise Demo0ReportRefusedError(
            f"section_13: marker {_CREATE_BLOCK_MARKER!r} not found in spec text"
        )

    index = marker_index + 1
    while index < len(lines) and not lines[index].strip().startswith(_FENCE_MARKER):
        index += 1
        if index >= len(lines):
            raise Demo0ReportRefusedError("section_13: no fenced block found after 'Create:'")
    index += 1

    paths: list[str] = []
    while index < len(lines) and lines[index].strip() != _FENCE_MARKER:
        stripped = lines[index].strip()
        if stripped:
            paths.append(stripped)
        index += 1

    if not paths:
        raise Demo0ReportRefusedError("section_13: no output paths found in 'Create:' block")
    return frozenset(paths)


def _title_case(text: str) -> str:
    """Capitalizes each word's first letter, preserving a word that is already fully uppercase
    (an acronym like `AA4` or `CLI`) rather than lower-casing it."""

    def _cap(word: str) -> str:
        if not word:
            return word
        if word.upper() == word and any(character.isalpha() for character in word):
            return word
        return word[0].upper() + word[1:]

    return " ".join(_cap(word) for word in text.split(" "))


# ---------------------------------------------------------------------------------------------
# B. Region markers and the narrative source (D19-01, D19-02).
# ---------------------------------------------------------------------------------------------

GENERATED_BEGIN: Final[str] = "<!-- generated:begin -->"
GENERATED_END: Final[str] = "<!-- generated:end -->"
NARRATIVE_BEGIN_PREFIX: Final[str] = "<!-- narrative:begin "
NARRATIVE_END_PREFIX: Final[str] = "<!-- narrative:end "

_GENERATED_MARKER_PATTERN: Final[re.Pattern[str]] = re.compile(
    r"<!-- generated:(begin|end) -->"
)

NARRATIVE_BLOCK_SLUGS: Final[frozenset[str]] = frozenset(
    {"current-architecture", "recommended-demo-control-profile", "next-specifications"}
)
_DIGIT_PATTERN: Final[re.Pattern[str]] = re.compile(r"\d")
_RULING_TERM_PATTERNS: Final[tuple[re.Pattern[str], ...]] = tuple(
    re.compile(rf"\b{re.escape(term)}\b", re.IGNORECASE) for term in RULING_VOCABULARY
)

# D19-01: the three narrative blocks follow these ordinals' generated regions.
NARRATIVE_ORDINAL_SLUGS: Final[dict[int, str]] = {
    3: "current-architecture",
    13: "recommended-demo-control-profile",
    15: "next-specifications",
}


def load_narrative(path: Path) -> dict:
    """Reads `path`, refusing on a missing file, unparseable JSON, a `blocks` key set that is not
    exactly `NARRATIVE_BLOCK_SLUGS`, an empty block, a block containing a digit, or a block
    matching a term from `RULING_VOCABULARY` (D19-01: no generated number and no ruling may enter
    through a narrative block)."""
    path = Path(path)
    if not path.is_file():
        raise Demo0ReportRefusedError(f"narrative: not found at {path}")
    try:
        parsed = json.loads(path.read_text(encoding="utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise Demo0ReportRefusedError(f"narrative: unparseable JSON: {exc}") from exc

    blocks = parsed.get("blocks") if isinstance(parsed, dict) else None
    if not isinstance(blocks, dict) or set(blocks) != NARRATIVE_BLOCK_SLUGS:
        raise Demo0ReportRefusedError(
            f"narrative: 'blocks' keys must equal exactly {sorted(NARRATIVE_BLOCK_SLUGS)}, "
            f"found {sorted(blocks) if isinstance(blocks, dict) else blocks!r}"
        )
    for slug, text in blocks.items():
        if not isinstance(text, str) or not text.strip():
            raise Demo0ReportRefusedError(f"narrative: {NARRATIVE_BLOCK_EMPTY}: block {slug!r}")
        if _DIGIT_PATTERN.search(text):
            raise Demo0ReportRefusedError(f"narrative: block {slug!r} contains a digit")
        for pattern in _RULING_TERM_PATTERNS:
            hit = pattern.search(text)
            if hit is not None:
                raise Demo0ReportRefusedError(
                    f"narrative: block {slug!r} contains ruling vocabulary {hit.group(0)!r}"
                )
    return blocks


def text_outside_generated_regions(text: str) -> str:
    """Removes every `generated:` region, markers included, and returns what remains -- the
    narrative blocks and any surrounding structure. Raises on a nested `generated:begin` or an
    unbalanced `generated:end`."""
    parts: list[str] = []
    depth = 0
    cursor = 0
    for match in _GENERATED_MARKER_PATTERN.finditer(text):
        if match.group(1) == "begin":
            if depth == 0:
                parts.append(text[cursor : match.start()])
            depth += 1
            if depth > 1:
                raise Demo0ReportRefusedError("region: nested 'generated:begin' marker")
        else:
            depth -= 1
            if depth < 0:
                raise Demo0ReportRefusedError("region: unbalanced 'generated:end' marker")
            if depth == 0:
                cursor = match.end()
    if depth != 0:
        raise Demo0ReportRefusedError("region: unbalanced generated markers (missing end)")
    parts.append(text[cursor:])
    return "".join(parts)


# ---------------------------------------------------------------------------------------------
# C. Claim rendering, extraction, and resolution (D19-03, D19-04).
# ---------------------------------------------------------------------------------------------

CLAIM_PATTERN: Final[re.Pattern[str]] = re.compile(r"\*\*(.+?)\*\* \(source: `([^`]+)`\)")


def render_claim_value(value: object) -> str:
    """The one canonical claim-value render: compact, sorted-key JSON."""
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(", ", ": "))


def render_claim(value: object, citation: str) -> str:
    """`**<rendered value>** (source: `<citation>`)` -- self-resolving, no registry indirection."""
    return f"**{render_claim_value(value)}** (source: `{citation}`)"


def extract_claims(text: str) -> tuple[dict, ...]:
    """Every `render_claim`-shaped citation in `text`, in document order, as `{"printed",
    "citation", "offset"}` dicts. `offset` is the character offset of the match's start."""
    return tuple(
        {"printed": match.group(1), "citation": match.group(2), "offset": match.start()}
        for match in CLAIM_PATTERN.finditer(text)
    )


def _escape_pointer_segment(segment: str) -> str:
    """RFC 6901 encode: `~` before `/`, the inverse order of decoding."""
    return segment.replace("~", "~0").replace("/", "~1")


def _walk_pointer(document: object, pointer: str) -> object:
    if pointer in ("", "/"):
        return document
    if not pointer.startswith("/"):
        raise Demo0ReportRefusedError(f"citation: pointer must start with '/': {pointer!r}")
    node = document
    for raw_segment in pointer.split("/")[1:]:
        segment = raw_segment.replace("~1", "/").replace("~0", "~")
        if isinstance(node, list):
            try:
                node = node[int(segment)]
            except (ValueError, IndexError) as exc:
                raise Demo0ReportRefusedError(
                    f"citation: pointer segment {raw_segment!r} invalid for a list"
                ) from exc
        elif isinstance(node, dict):
            if segment not in node:
                raise Demo0ReportRefusedError(
                    f"citation: pointer segment {raw_segment!r} not found"
                )
            node = node[segment]
        else:
            raise Demo0ReportRefusedError(
                f"citation: cannot descend into {type(node).__name__} at {raw_segment!r}"
            )
    return node


def _citation_resolves_inside_citable_dir(path_part: str, *, repository_root: Path) -> bool:
    """Plan 19-11 (CR-01, T-19-35): resolves `path_part` and `CITABLE_ARTIFACT_DIR` against
    `repository_root`, non-strict, and returns whether the resolved citable directory is among
    the resolved path's `Path.parents` -- membership, never a string-prefix test, so a directory
    junction or symlink that `Path.resolve()` follows outside `generated/demo/` is caught even
    when its own name textually extends the citable directory's (e.g. `generated/demo-sibling`).
    Any `OSError` or `ValueError` raised while resolving is treated as not confined."""
    try:
        full = (Path(repository_root) / path_part).resolve()
        citable = (Path(repository_root) / CITABLE_ARTIFACT_DIR).resolve()
    except (OSError, ValueError):
        return False
    return citable in full.parents


def resolve_citation(citation: str, *, repository_root: Path) -> object:
    """Splits `citation` on the first `#`. The path half must start with
    `generated/demo/`, contain no `..` segment, end in `.json`, and contain none of
    `CITATION_FORBIDDEN_PATH_CHARACTERS` -- and its resolved path must have the resolved
    `generated/demo/` among its `Path.parents` -- refused, `CITATION_OUTSIDE_CITABLE_DIR`, before
    any file is opened (CR-01, T-19-35: a backslash or a directory link can otherwise escape the
    citable directory). Loads the file and walks the RFC 6901 pointer, decoding `~1` and `~0`,
    with array indices as decimal strings; `""`/`"/"` resolves to the whole document."""
    if "#" not in citation:
        raise Demo0ReportRefusedError(f"citation: no '#' pointer separator in {citation!r}")
    path_part, pointer_part = citation.split("#", 1)
    segments = path_part.split("/")
    if (
        not path_part.startswith(f"{CITABLE_ARTIFACT_DIR}/")
        or ".." in segments
        or not path_part.endswith(".json")
    ):
        raise Demo0ReportRefusedError(f"{CITATION_OUTSIDE_CITABLE_DIR}: {citation!r}")

    if any(character in path_part for character in CITATION_FORBIDDEN_PATH_CHARACTERS):
        raise Demo0ReportRefusedError(f"{CITATION_OUTSIDE_CITABLE_DIR}: {citation!r}")

    if not _citation_resolves_inside_citable_dir(path_part, repository_root=repository_root):
        raise Demo0ReportRefusedError(f"{CITATION_OUTSIDE_CITABLE_DIR}: {citation!r}")

    full_path = Path(repository_root) / path_part
    if not full_path.is_file():
        raise Demo0ReportRefusedError(f"citation: artifact not found at {full_path}")
    document = json.loads(full_path.read_text(encoding="utf-8"))
    return _walk_pointer(document, pointer_part)


def claim_mismatches(text: str, *, repository_root: Path) -> list[str]:
    """One `"<offset>: <citation>: printed <p> resolved <r>"` per claim whose
    `render_claim_value(resolve_citation(...))` differs from its printed text; a citation that
    refuses to resolve is reported the same way."""
    mismatches: list[str] = []
    for claim in extract_claims(text):
        try:
            resolved = resolve_citation(claim["citation"], repository_root=repository_root)
        except Demo0ReportRefusedError as exc:
            mismatches.append(f"{claim['offset']}: {claim['citation']}: refused: {exc}")
            continue
        rendered = render_claim_value(resolved)
        if rendered != claim["printed"]:
            mismatches.append(
                f"{claim['offset']}: {claim['citation']}: "
                f"printed {claim['printed']} resolved {rendered}"
            )
    return mismatches


_SUMMARY_CITATION_PREFIX: Final[str] = f"{CITABLE_ARTIFACT_DIR}/{_SUMMARY_FILENAME}"


def mask_volatile_claims(text: str) -> str:
    """Replaces the printed value of every claim whose citation is
    `generated/demo/demo_0_summary.json#<p>` with `<p>` a member of
    `hayes_verify.demo0_summary.VOLATILE_FIELD_POINTERS` -- the printed text becomes the literal
    `<volatile>`, the citation itself is left untouched. Every other claim's printed text is left
    exactly as it appears (plan 19-07, D19-22): the allowlist names exact pointers, never
    prefixes, so a sibling or non-volatile field is never masked."""

    def _mask(match: re.Match) -> str:
        citation = match.group(2)
        file_part, separator, pointer = citation.partition("#")
        is_summary_citation = separator and file_part == _SUMMARY_CITATION_PREFIX
        if is_summary_citation and pointer in VOLATILE_FIELD_POINTERS:
            return f"**<volatile>** (source: `{citation}`)"
        return match.group(0)

    return CLAIM_PATTERN.sub(_mask, text)


def _summary_citation(pointer: str) -> str:
    return f"{CITABLE_ARTIFACT_DIR}/{_SUMMARY_FILENAME}#/{pointer}"


def _artifact_citation(filename: str, pointer: str) -> str:
    return f"{CITABLE_ARTIFACT_DIR}/{filename}#{pointer}"


def _bullet(label: str, value: object, citation: str) -> str:
    """One `- <label>: <rendered claim>` line -- the single formatting rule every section body
    below reuses, so no branch below hand-assembles a claim line itself."""
    return f"- {label}: {render_claim(value, citation)}"


def _summary_bullet(summary: dict, key: str) -> str:
    return _bullet(key, summary[key], _summary_citation(key))


def _escape_cell(value: object) -> str:
    """Table cells carry raw artifact text (a `blocking_reason`, a `spec_text`) that can contain
    a literal `|` or newline; both would corrupt the enclosing Markdown table if left as-is."""
    return str(value).replace("|", "\\|").replace("\n", " ")


def _table(headers: list[str], rows: list[list[object]]) -> list[str]:
    """A Markdown pipe table. Callers pre-format every cell (via `_escape_cell` for raw text, or
    `render_claim`/`str` for an already-safe value) before calling this -- it only joins."""
    lines = [
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join("---" for _ in headers) + " |",
    ]
    for row in rows:
        lines.append("| " + " | ".join(str(cell) for cell in row) + " |")
    return lines


# ---------------------------------------------------------------------------------------------
# D. The artifact inventory (OUT-01).
# ---------------------------------------------------------------------------------------------

# One entry per `generated/demo/*.json` file this milestone's phases emit. `requirement` and
# `emitting_phase` are the report's own record of what built each artifact -- read here, not
# re-derived from any other module.
ARTIFACT_INVENTORY: Final[dict[str, dict]] = {
    "demo_0_authority_record.json": {
        "requirement": "AUTH-01..AUTH-04",
        "emitting_phase": "Phase 15",
    },
    "demo_0_control_support_matrix.json": {
        "requirement": "CTRL-01..CTRL-06",
        "emitting_phase": "Phase 16",
    },
    "demo_0_execution_path_reconciliation.json": {
        "requirement": "EXEC-01, EXEC-02",
        "emitting_phase": "Phase 17",
    },
    "demo_0_external_target_criteria.json": {
        "requirement": "TGT-01",
        "emitting_phase": "Phase 17",
    },
    "demo_0_evaluator_code_manifest.json": {
        "requirement": "EXEC-02",
        "emitting_phase": "Phase 17",
    },
    "demo_0_component_reuse_matrix.json": {
        "requirement": "REUSE-01, REUSE-03",
        "emitting_phase": "Phase 18",
    },
    "demo_0_runtime_gap_matrix.json": {
        "requirement": "REUSE-02",
        "emitting_phase": "Phase 18",
    },
    "demo_0_summary.json": {
        "requirement": "OUT-03, OUT-04, AUTH-01",
        "emitting_phase": "Phase 19",
    },
}


def _build_artifact_inventory_rows(
    *, repository_root: Path, spec_output_paths: frozenset[str]
) -> list[list[str]]:
    """One row per file on disk under `generated/demo/*.json`, refusing
    `ARTIFACT_INVENTORY_UNDECLARED` for an on-disk file `ARTIFACT_INVENTORY` does not name, and
    `ARTIFACT_INVENTORY_ABSENT` for a declared file missing from disk."""
    demo_dir = Path(repository_root) / "generated" / "demo"
    on_disk = sorted(demo_dir.glob("*.json"))
    on_disk_names = {path.name for path in on_disk}

    for name in on_disk_names:
        if name not in ARTIFACT_INVENTORY:
            raise Demo0ReportRefusedError(f"{ARTIFACT_INVENTORY_UNDECLARED}: {name}")
    for name in ARTIFACT_INVENTORY:
        if name not in on_disk_names:
            raise Demo0ReportRefusedError(f"{ARTIFACT_INVENTORY_ABSENT}: {name}")

    rows: list[list[str]] = []
    for path in on_disk:
        rel_path = f"{CITABLE_ARTIFACT_DIR}/{path.name}"
        status = (
            "SPEC_NAMED" if rel_path in spec_output_paths else "REPOSITORY_CONVENTION_PRECURSOR"
        )
        meta = ARTIFACT_INVENTORY[path.name]
        rows.append([rel_path, status, meta["requirement"], meta["emitting_phase"]])
    return rows


# ---------------------------------------------------------------------------------------------
# E. Section bodies.
# ---------------------------------------------------------------------------------------------


def _section_1(ctx: dict) -> list[str]:
    summary = ctx["summary"]
    lines: list[str] = ["Identity:", ""]

    def _identity_row(label: str, key: str) -> list[str]:
        return [label, render_claim(summary[key], _summary_citation(key))]

    lines.extend(
        _table(
            ["Field", "Value"],
            [
                _identity_row("Hayes commit", "hayes_verify_commit"),
                _identity_row("Hayes branch", "hayes_verify_branch"),
                _identity_row("EMS commit", "ems_commit"),
                _identity_row("EMS branch", "ems_branch"),
                _identity_row("EMS latest tag", "ems_latest_tag"),
                _identity_row("EMS dirty-path count", "ems_dirty_path_count"),
            ],
        )
    )
    lines.append("")
    lines.append("Phase 15 comparison:")
    lines.append("")
    comparison = summary["reconciliation_evidence"]["ems_identity"]["comparison"]
    comparison_rows = []
    for field in sorted(comparison):
        entry = comparison[field]
        base = f"reconciliation_evidence/ems_identity/comparison/{field}"
        comparison_rows.append(
            [
                field,
                render_claim(entry["build_time"], _summary_citation(f"{base}/build_time")),
                render_claim(entry["phase_fifteen"], _summary_citation(f"{base}/phase_fifteen")),
                render_claim(entry["diverged"], _summary_citation(f"{base}/diverged")),
            ]
        )
    lines.extend(_table(["Field", "Build time", "Phase 15", "Diverged"], comparison_rows))
    lines.append("")
    lines.append("### Artifact inventory")
    lines.append("")
    inventory_rows = _build_artifact_inventory_rows(
        repository_root=ctx["repository_root"], spec_output_paths=ctx["spec_output_paths"]
    )
    lines.extend(_table(["Path", "Status", "Requirement", "Emitting phase"], inventory_rows))
    lines.append("")
    lines.append(
        f"This report is committed at the spec's own path (`{REPORT_PATH_RELATIVE}`), so no path "
        "deviation exists. `generated/` is gitignored and its artifacts are committed deliberately."
    )
    return lines


def _section_2(ctx: dict) -> list[str]:
    source_ledger = ctx["authority_record"]["source_ledger"]
    rows = [
        [_escape_cell(entry["path"]), _escape_cell(entry["classification"])]
        for entry in source_ledger
    ]
    lines = _table(["Path", "Classification"], rows)
    lines.append("")
    citation = _artifact_citation(_AUTHORITY_RECORD_FILENAME, "/source_ledger")
    lines.append(f"{len(source_ledger)} source-ledger entries (see `{citation}`).")
    return lines


def _section_3(ctx: dict) -> list[str]:
    inventory = ctx["authority_record"]["component_inventory"]
    rows = [
        [
            component["spec_item"],
            component["status"],
            _escape_cell(", ".join(component["discovered_paths"])),
        ]
        for component in sorted(inventory, key=lambda component: component["spec_item"])
    ]
    return _table(["Spec item", "Status", "Discovered paths"], rows)


def _section_4(ctx: dict) -> list[str]:
    matrix = ctx["matrix"]
    validation = matrix["validation"]
    lines: list[str] = []
    for key in (
        "EXPECTED_CONTROL_COUNT",
        "DISCOVERED_CONTROL_COUNT",
        "UNIQUE_CONTROL_IDS",
        "EMS_CTRL_001_PRESENT",
        "EMS_CTRL_080_PRESENT",
        "MISSING_CONTROL_IDS",
        "DUPLICATE_CONTROL_IDS",
    ):
        citation = _artifact_citation(_MATRIX_FILENAME, f"/validation/{key}")
        lines.append(_bullet(key, validation[key], citation))
    lines.append("")
    counts = matrix["derived_counts"]["machine_support_state_counts"]
    rows = []
    for state in sorted(counts):
        pointer = f"/derived_counts/machine_support_state_counts/{state}"
        citation = _artifact_citation(_MATRIX_FILENAME, pointer)
        rows.append([state, render_claim(counts[state], citation)])
    lines.extend(_table(["State", "Count"], rows))
    return lines


def _section_5(ctx: dict) -> list[str]:
    summary = ctx["summary"]
    lines = [
        _summary_bullet(summary, "machine_ready_count"),
        _summary_bullet(summary, "demo_eligible_count"),
        _summary_bullet(summary, "demo_eligible_control_ids"),
        "",
    ]
    ids = summary["demo_eligible_control_ids"]
    if not ids:
        lines.append("No control is machine-ready or demo-eligible.")
    else:
        lines.extend(_table(["Control ID"], [[control_id] for control_id in ids]))
    return lines


def _section_6(ctx: dict) -> list[str]:
    matrix = ctx["matrix"]
    counts = matrix["derived_counts"]["machine_support_state_counts"]
    rows_by_state: dict[str, list[dict]] = {}
    for row in matrix["rows"]:
        rows_by_state.setdefault(row["machine_support_state"], []).append(row)

    lines: list[str] = []
    for state in ("UNSUPPORTED", "AUTHORITY_GAP"):
        pointer = f"/derived_counts/machine_support_state_counts/{state}"
        citation = _artifact_citation(_MATRIX_FILENAME, pointer)
        lines.append(f"#### {state}")
        lines.append("")
        lines.append(_bullet(state, counts[state], citation))
        lines.append("")
        state_rows = sorted(rows_by_state.get(state, []), key=lambda row: row["control_id"])
        table_rows = [
            [row["control_id"], _escape_cell(row["blocking_reason"])] for row in state_rows
        ]
        lines.extend(_table(["Control ID", "Blocking reason"], table_rows))
        lines.append("")

    excluded_states = ("UNSUPPORTED", "AUTHORITY_GAP", "MACHINE_READY", "HUMAN_REVIEW_REQUIRED")
    other_states = sorted(state for state in counts if state not in excluded_states)
    for state in other_states:
        pointer = f"/derived_counts/machine_support_state_counts/{state}"
        citation = _artifact_citation(_MATRIX_FILENAME, pointer)
        lines.append(_bullet(state, counts[state], citation))
    return lines


def _section_7(ctx: dict) -> list[str]:
    summary = ctx["summary"]
    lines = [_summary_bullet(summary, "human_review_control_ids"), ""]
    human_review_rows = [[control_id] for control_id in summary["human_review_control_ids"]]
    lines.extend(_table(["Control ID"], human_review_rows))
    lines.append("")
    lines.append(_summary_bullet(summary, "machine_support_human_review_control_ids"))
    lines.append("")
    machine_support_rows = [
        [control_id] for control_id in summary["machine_support_human_review_control_ids"]
    ]
    lines.extend(_table(["Control ID"], machine_support_rows))
    lines.append("")
    figures = summary["reconciliation_evidence"]["derived_figures"]
    difference_ids = figures["human_review_difference_control_ids"]
    difference_citation = _summary_citation(
        "reconciliation_evidence/derived_figures/human_review_difference_control_ids"
    )
    lines.append(
        _bullet("human_review_difference_control_ids", difference_ids, difference_citation)
    )
    lines.append("")
    lines.append(
        "The section 12 human-review list is cross-cutting: it overlaps the two partition lists "
        "above and is not added to either of them."
    )
    return lines


def _section_8(ctx: dict) -> list[str]:
    figures = ctx["summary"]["reconciliation_evidence"]["derived_figures"]
    counts = figures["requires_runtime_evidence_counts"]
    lines = []
    for key in sorted(counts):
        pointer = f"reconciliation_evidence/derived_figures/requires_runtime_evidence_counts/{key}"
        lines.append(_bullet(key, counts[key], _summary_citation(pointer)))
    return lines


def _section_9(ctx: dict) -> list[str]:
    answers = ctx["exec_recon"]["answers"]
    rows = [
        [
            answer["question_id"],
            _escape_cell(answer["spec_text"]),
            answer["answer"],
            str(answer["demo_ready"]),
        ]
        for answer in answers
    ]
    lines = _table(["Question", "Spec text", "Answer", "Demo ready"], rows)
    lines.append("")
    lines.append(_summary_bullet(ctx["summary"], "generic_cli_demo_ready"))
    return lines


def _section_10(ctx: dict) -> list[str]:
    reuse_matrix = ctx["reuse_matrix"]
    components = sorted(
        reuse_matrix["components"], key=lambda component: component["spec_item"]
    )
    rows = [
        [
            component["spec_item"],
            _escape_cell(component["spec_phrase"]),
            component["classification"],
        ]
        for component in components
    ]
    lines = _table(["Spec item", "Spec phrase", "Classification"], rows)
    lines.append("")
    lines.append(
        _bullet(
            "component_count",
            reuse_matrix["component_count"],
            _artifact_citation(_REUSE_MATRIX_FILENAME, "/component_count"),
        )
    )
    lines.append("")
    figures = ctx["summary"]["reconciliation_evidence"]["derived_figures"]
    counts = figures["reuse_classification_counts"]
    for key in sorted(counts):
        pointer = f"reconciliation_evidence/derived_figures/reuse_classification_counts/{key}"
        lines.append(_bullet(key, counts[key], _summary_citation(pointer)))
    lines.append("")
    lengths = figures["list_lengths"]
    length_pointer = "reconciliation_evidence/derived_figures/list_lengths/reusable_aa4_components"
    lines.append(
        _bullet(
            "reusable_aa4_components_length",
            lengths["reusable_aa4_components"],
            _summary_citation(length_pointer),
        )
    )
    return lines


def _section_11(ctx: dict) -> list[str]:
    gap_matrix = ctx["gap_matrix"]
    gaps = sorted(gap_matrix["gaps"], key=lambda gap: gap["gap_number"])
    rows = [[gap["gap_number"], _escape_cell(gap["phrase"]), gap["status"]] for gap in gaps]
    lines = _table(["Gap number", "Phrase", "Status"], rows)
    lines.append("")
    gap_count_citation = _artifact_citation(_GAP_MATRIX_FILENAME, "/gap_count")
    lines.append(_bullet("gap_count", gap_matrix["gap_count"], gap_count_citation))
    lines.append("")
    counts = ctx["summary"]["reconciliation_evidence"]["derived_figures"]["gap_status_counts"]
    for key in sorted(counts):
        pointer = f"reconciliation_evidence/derived_figures/gap_status_counts/{key}"
        lines.append(_bullet(key, counts[key], _summary_citation(pointer)))
    lines.append("")
    lines.append(_summary_bullet(ctx["summary"], "RUNTIME_GAP_COUNT"))
    lines.append("")
    to_close = sorted(ctx["summary"]["runtime_gaps_to_close"], key=lambda gap: gap["gap_number"])
    rows2 = [[gap["gap_number"], _escape_cell(gap["phrase"]), gap["status"]] for gap in to_close]
    lines.extend(_table(["Gap number", "Phrase", "Status"], rows2))
    return lines


def _section_12(ctx: dict) -> list[str]:
    ext_criteria = ctx["ext_criteria"]
    rows = [
        [criterion["criterion_id"], _escape_cell(criterion["spec_text"])]
        for criterion in ext_criteria["criteria"]
    ]
    lines = _table(["Criterion", "Spec text"], rows)
    lines.append("")
    candidates_citation = _artifact_citation(_EXTERNAL_TARGET_FILENAME, "/candidates")
    lines.append(_bullet("candidates", ext_criteria["candidates"], candidates_citation))
    lines.append("")
    lines.append(_summary_bullet(ctx["summary"], "external_target_class"))
    return lines


def _section_13(ctx: dict) -> list[str]:
    summary = ctx["summary"]
    lines = [_summary_bullet(summary, "demo_eligible_control_ids"), ""]
    if not summary["demo_eligible_control_ids"]:
        lines.append("The recommended demo control profile is the empty set.")
    lines.append("")
    figures = summary["reconciliation_evidence"]["derived_figures"]
    conditions = sorted(
        figures["section_seven_conditions"], key=lambda condition: condition["ordinal"]
    )
    counts = figures["condition_not_demonstrated_counts"]
    rows = []
    for condition in conditions:
        ordinal_key = str(condition["ordinal"])
        pointer = (
            f"reconciliation_evidence/derived_figures/condition_not_demonstrated_counts/"
            f"{ordinal_key}"
        )
        rows.append(
            [
                condition["ordinal"],
                _escape_cell(condition["title"]),
                render_claim(counts[ordinal_key], _summary_citation(pointer)),
            ]
        )
    lines.extend(_table(["Ordinal", "Condition", "Not demonstrated count"], rows))
    return lines


def _section_14(ctx: dict) -> list[str]:
    summary = ctx["summary"]
    lines = [
        _summary_bullet(summary, "DEMO_0_STATUS"),
        _summary_bullet(summary, "BLOCKING_REASON"),
        "",
    ]
    counter_evidence = summary["reconciliation_evidence"]["counter_evidence"]
    rows = []
    for index, entry in enumerate(counter_evidence):
        pointer_base = f"reconciliation_evidence/counter_evidence/{index}"
        value_claim = render_claim(entry["value"], _summary_citation(f"{pointer_base}/value"))
        rung_claim = render_claim(entry["rung"], _summary_citation(f"{pointer_base}/rung"))
        limitation_or_reason = entry["limitation"] or entry["reason"] or "None"
        rows.append([entry["counter"], value_claim, rung_claim, _escape_cell(limitation_or_reason)])
    lines.extend(_table(["Counter", "Value", "Rung", "Limitation or reason"], rows))
    lines.append("")
    for entry in counter_evidence:
        if entry["commands"]:
            lines.append(f"- `{entry['counter']}` commands:")
            for command in entry["commands"]:
                lines.append(f"  - `{command['command']}` -> `{command['measured_status']}`")
    lines.append("")
    departures = summary["reconciliation_evidence"]["departures"]
    if not departures:
        lines.append("No departure is recorded.")
    else:
        rows2 = [
            [_escape_cell(departure["key"]), _escape_cell(departure["statement"])]
            for departure in departures
        ]
        lines.extend(_table(["Key", "Statement"], rows2))
    lines.append("")
    figures = summary["reconciliation_evidence"]["derived_figures"]
    blocking_counts = figures["blocking_reason_counts"]
    for key in sorted(blocking_counts):
        pointer_prefix = "reconciliation_evidence/derived_figures/blocking_reason_counts/"
        pointer = pointer_prefix + _escape_pointer_segment(key)
        claim = render_claim(blocking_counts[key], _summary_citation(pointer))
        lines.append(f"- {key}: {claim}")
    return lines


def _section_15(ctx: dict) -> list[str]:
    summary = ctx["summary"]
    next_specs = summary["next_specifications"]
    rows = []
    for index, spec in enumerate(next_specs):
        ordinal_pointer = _summary_citation(f"next_specifications/{index}/ordinal")
        title_pointer = _summary_citation(f"next_specifications/{index}/title")
        ordinal_claim = render_claim(spec["ordinal"], ordinal_pointer)
        title_claim = render_claim(spec["title"], title_pointer)
        rows.append([ordinal_claim, title_claim])
    lines = _table(["Ordinal", "Title"], rows)
    lines.append("")
    lines.append(_summary_bullet(summary, "NEXT_GATE"))
    gate_record = summary["next_gate_record"]
    gate_state_citation = _summary_citation("next_gate_record/gate_state")
    lines.append(
        _bullet("next_gate_record.gate_state", gate_record["gate_state"], gate_state_citation)
    )
    lines.append(
        _bullet(
            "next_gate_record.performable_by",
            gate_record["performable_by"],
            _summary_citation("next_gate_record/performable_by"),
        )
    )
    label = gate_record["RECOMMENDATION_PREPARED"]["label"]
    lines.append(
        _bullet(
            "RECOMMENDATION_PREPARED.label",
            label,
            _summary_citation("next_gate_record/RECOMMENDATION_PREPARED/label"),
        )
    )
    lines.append("")
    items = gate_record["RECOMMENDATION_PREPARED"]["review_items"]
    rows2 = [[item["item_id"], item["subject"], _escape_cell(item["evidence"])] for item in items]
    lines.extend(_table(["Item", "Subject", "Evidence"], rows2))
    return lines


_SECTION_BUILDERS: Final[dict[int, object]] = {
    1: _section_1,
    2: _section_2,
    3: _section_3,
    4: _section_4,
    5: _section_5,
    6: _section_6,
    7: _section_7,
    8: _section_8,
    9: _section_9,
    10: _section_10,
    11: _section_11,
    12: _section_12,
    13: _section_13,
    14: _section_14,
    15: _section_15,
}


def _section_body(ordinal: int, ctx: dict) -> list[str]:
    """The generated body for one report section, keyed by its spec section 13 ordinal.
    Unprefixed names throughout the section builders above are summary keys (D19-01's
    builder-owns-every-number rule)."""
    builder = _SECTION_BUILDERS.get(ordinal)
    if builder is None:
        return ["No generated claim for this section."]
    return builder(ctx)


# ---------------------------------------------------------------------------------------------
# F. The complete report.
# ---------------------------------------------------------------------------------------------


def _load_json_artifact(repository_root: Path, filename: str) -> dict:
    path = Path(repository_root) / "generated" / "demo" / filename
    if not path.is_file():
        raise Demo0ReportRefusedError(f"artifact: not found at {path}")
    return json.loads(path.read_text(encoding="utf-8"))


def _validate_summary_schema(summary: dict) -> list[str]:
    """Returns one `"<json_path>: <message>"` per schema violation of `summary` against
    `demo0_summary.SCHEMA_PATH`, empty when it validates. Extracted as its own named function --
    not inlined into `load_summary` -- so plan 19-06's mutation-kill M19-31 can swap exactly this
    one check without swapping `load_summary` wholesale."""
    schema = json.loads(SUMMARY_SCHEMA_PATH.read_text(encoding="utf-8"))
    validator = Draft202012Validator(schema)
    errors = sorted(validator.iter_errors(summary), key=lambda error: list(error.path))
    return [f"{error.json_path}: {error.message}" for error in errors]


def load_summary(path: Path) -> dict:
    """Reads the summary artifact at `path`, refusing -- `Demo0ReportRefusedError`, never a
    silent pass-through -- on a missing file (`SUMMARY_MISSING`), bytes that do not parse to a
    JSON object (`SUMMARY_UNPARSEABLE`), a schema violation against `demo0_summary.SCHEMA_PATH`
    (`SUMMARY_SCHEMA_INVALID`), or a cross-field disagreement caught by `demo0_summary`'s own
    `_semantic_contradictions` (`SUMMARY_SEMANTICALLY_CONTRADICTORY`). Neither check is retyped
    here -- both are the same functions `write_summary` itself runs before writing."""
    path = Path(path)
    if not path.is_file():
        raise Demo0ReportRefusedError(f"summary: {SUMMARY_MISSING}: not found at {path}")
    try:
        summary = json.loads(path.read_text(encoding="utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise Demo0ReportRefusedError(f"summary: {SUMMARY_UNPARSEABLE}: {exc}") from exc
    if not isinstance(summary, dict):
        raise Demo0ReportRefusedError(
            f"summary: {SUMMARY_UNPARSEABLE}: top-level JSON value is not an object"
        )

    schema_errors = _validate_summary_schema(summary)
    if schema_errors:
        raise Demo0ReportRefusedError(f"summary: {SUMMARY_SCHEMA_INVALID}: {schema_errors[0]}")

    contradictions = summary_semantic_contradictions(summary)
    if contradictions:
        raise Demo0ReportRefusedError(
            f"summary: {SUMMARY_SEMANTICALLY_CONTRADICTORY}: {contradictions[0]}"
        )

    return summary


def build_report(*, repository_root: Path, summary_path: Path, narrative_path: Path) -> str:
    """Emits the title, then the parsed report sections in spec order -- each `## N. Title`
    heading inside a `generated:` region -- with the three narrative blocks merged in after
    sections 3, 13 and 15's own generated regions. Runs the module's own semantic self-checks
    (`Demo0ReportInvalidError`) before returning: every claim resolves, no digit sits outside a
    generated region, and exactly one artifact-inventory subsection exists."""
    repository_root = Path(repository_root)
    if not SPEC_PATH.is_file():
        raise Demo0ReportRefusedError(f"spec: not found at {SPEC_PATH}")
    spec_text = SPEC_PATH.read_text(encoding="utf-8")
    section_titles = parse_report_section_titles(spec_text)
    spec_output_paths = parse_spec_output_paths(spec_text)

    summary = load_summary(Path(summary_path))

    ctx = {
        "summary": summary,
        "matrix": _load_json_artifact(repository_root, _MATRIX_FILENAME),
        "reuse_matrix": _load_json_artifact(repository_root, _REUSE_MATRIX_FILENAME),
        "gap_matrix": _load_json_artifact(repository_root, _GAP_MATRIX_FILENAME),
        "authority_record": _load_json_artifact(repository_root, _AUTHORITY_RECORD_FILENAME),
        "exec_recon": _load_json_artifact(repository_root, _EXEC_RECON_FILENAME),
        "ext_criteria": _load_json_artifact(repository_root, _EXTERNAL_TARGET_FILENAME),
        "repository_root": repository_root,
        "spec_output_paths": spec_output_paths,
    }

    narrative = load_narrative(Path(narrative_path))

    title_line = "# DEMO-0 Current Authority and Supported-Control Reconciliation"
    lines: list[str] = [GENERATED_BEGIN, title_line, GENERATED_END, ""]
    for ordinal, title in section_titles:
        lines.append(GENERATED_BEGIN)
        lines.append(f"## {ordinal}. {_title_case(title)}")
        lines.append("")
        lines.extend(_section_body(ordinal, ctx))
        lines.append(GENERATED_END)
        lines.append("")

        slug = NARRATIVE_ORDINAL_SLUGS.get(ordinal)
        if slug is not None:
            lines.append(f"{NARRATIVE_BEGIN_PREFIX}{slug} -->")
            lines.append(narrative[slug])
            lines.append(f"{NARRATIVE_END_PREFIX}{slug} -->")
            lines.append("")

    text = "\n".join(lines).rstrip("\n") + "\n"

    mismatches = claim_mismatches(text, repository_root=repository_root)
    if mismatches:
        raise Demo0ReportInvalidError(
            f"claim_mismatches found {len(mismatches)} mismatch(es); first: {mismatches[0]}"
        )
    outside = text_outside_generated_regions(text)
    if _DIGIT_PATTERN.search(outside):
        raise Demo0ReportInvalidError("a digit appears outside a generated region")
    if text.count("### Artifact inventory") != 1:
        raise Demo0ReportInvalidError(
            f"expected exactly one '### Artifact inventory' subsection, found "
            f"{text.count('### Artifact inventory')}"
        )
    return text


def write_report(text: str, *, output_path: Path) -> None:
    """UTF-8 bytes, LF newlines, one trailing newline -- atomic `.tmp` write plus `os.replace`,
    unlink on failure."""
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    if not text.endswith("\n"):
        text = text + "\n"
    data = text.encode("utf-8")
    tmp_path = output_path.with_name(output_path.name + ".tmp")
    try:
        with tmp_path.open("wb") as handle:
            handle.write(data)
        os.replace(tmp_path, output_path)
    except BaseException:
        try:
            tmp_path.unlink()
        except FileNotFoundError:
            pass
        raise


# ---------------------------------------------------------------------------------------------
# CLI entry point.
# ---------------------------------------------------------------------------------------------


def main(argv: list[str] | None = None) -> int:
    """Builds and writes the report. Returns `EXIT_REPORT_REFUSED` (6) if the spec, summary,
    an artifact or the narrative source cannot be read as expected, `EXIT_REPORT_INVALID` (3) if
    the module's own semantic checks fail, else 0. Reproduction (never a bare `python`, T-1-28)
    is always via `./.venv/Scripts/python.exe -m hayes_verify.demo0_report`."""
    parser = argparse.ArgumentParser(
        description=(
            "Build the DEMO-0 human-readable capability reconciliation report (OUT-01, OUT-02)."
        )
    )
    parser.add_argument("--repository-root", default=None, help="Repository root.")
    parser.add_argument("--summary", default=None, help="Summary artifact input path.")
    parser.add_argument("--narrative", default=None, help="Narrative source input path.")
    parser.add_argument("--output", default=None, help="Report output path.")
    args = parser.parse_args(argv)

    repository_root = (
        Path(args.repository_root) if args.repository_root is not None else _REPOSITORY_ROOT
    )
    summary_path = Path(args.summary) if args.summary is not None else DEFAULT_SUMMARY_PATH
    narrative_path = Path(args.narrative) if args.narrative is not None else NARRATIVE_PATH
    output_path = Path(args.output) if args.output is not None else REPORT_PATH

    try:
        text = build_report(
            repository_root=repository_root,
            summary_path=summary_path,
            narrative_path=narrative_path,
        )
    except Demo0ReportRefusedError as exc:
        print(f"Demo0ReportRefusedError: {exc}", file=sys.stderr)
        return EXIT_REPORT_REFUSED
    except Demo0ReportInvalidError as exc:
        print(f"Demo0ReportInvalidError: {exc}", file=sys.stderr)
        return EXIT_REPORT_INVALID

    write_report(text, output_path=output_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
