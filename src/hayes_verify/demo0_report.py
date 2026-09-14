"""Build `docs/demo/DEMO_0_CURRENT_CAPABILITY_RECONCILIATION.md`, the fifteen-section human
-readable report the spec's own section 13 names (Phase 19 plan 19-01, OUT-01, OUT-02).

This module owns every table, heading and number in the report: the fifteen section headings are
parsed from the spec text rather than retyped (D19-01), and every quantitative claim carries an
inline citation naming the artifact and JSON pointer -- or, for a matrix/reuse-matrix/gap-matrix
field, the artifact path -- it was read from (D19-03). Authored prose is confined to three
narrative regions merged from `docs/demo/DEMO_0_REPORT_NARRATIVE.json` at build time (D19-02); the
committed report is a pure build output, never hand-edited between rebuilds.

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

from hayes_verify.demo0_execution_path_reconciliation import SPEC_PATH

SCHEMA_VERSION: Final[str] = "1.0.0"

_REPOSITORY_ROOT: Final[Path] = Path(__file__).resolve().parents[2]
REPORT_PATH: Final[Path] = (
    _REPOSITORY_ROOT / "docs" / "demo" / "DEMO_0_CURRENT_CAPABILITY_RECONCILIATION.md"
)
NARRATIVE_PATH: Final[Path] = _REPOSITORY_ROOT / "docs" / "demo" / "DEMO_0_REPORT_NARRATIVE.json"
DEFAULT_SUMMARY_PATH: Final[Path] = (
    _REPOSITORY_ROOT / "generated" / "demo" / "demo_0_summary.json"
)
_MATRIX_FILENAME: Final[str] = "demo_0_control_support_matrix.json"
_REUSE_MATRIX_FILENAME: Final[str] = "demo_0_component_reuse_matrix.json"
_GAP_MATRIX_FILENAME: Final[str] = "demo_0_runtime_gap_matrix.json"

EXIT_REPORT_INVALID: Final[int] = 3
EXIT_REPORT_REFUSED: Final[int] = 6


class Demo0ReportRefusedError(ValueError):
    """Raised when the spec text, the summary, an artifact, or the narrative source cannot be
    read as expected."""


class Demo0ReportInvalidError(ValueError):
    """Raised when the built report fails one of this module's own semantic self-checks."""


# ---------------------------------------------------------------------------------------------
# A. Spec section 13's report section list, parsed rather than retyped (D19-01).
# ---------------------------------------------------------------------------------------------

_REPORT_LIST_MARKER: Final[str] = "Human-readable report containing:"
_NUMBERED_ITEM_PATTERN: Final[re.Pattern[str]] = re.compile(r"^(\d+)\.\s+(.+?)[;.]$")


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
# B. The narrative source (D19-02).
# ---------------------------------------------------------------------------------------------

NARRATIVE_BLOCK_SLUGS: Final[frozenset[str]] = frozenset(
    {"current-architecture", "recommended-demo-control-profile", "next-specifications"}
)
_DIGIT_PATTERN: Final[re.Pattern[str]] = re.compile(r"\d")

# D19-01: the three narrative blocks follow these ordinals' generated regions.
NARRATIVE_ORDINAL_SLUGS: Final[dict[int, str]] = {
    3: "current-architecture",
    13: "recommended-demo-control-profile",
    15: "next-specifications",
}


def load_narrative(path: Path) -> dict:
    """Reads `path`, refusing on a missing file, unparseable JSON, a `blocks` key set that is not
    exactly `NARRATIVE_BLOCK_SLUGS`, an empty block, or any block containing a digit (D19-01: no
    generated number may enter through a narrative block)."""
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
            raise Demo0ReportRefusedError(f"narrative: block {slug!r} is empty")
        if _DIGIT_PATTERN.search(text):
            raise Demo0ReportRefusedError(f"narrative: block {slug!r} contains a digit")
    return blocks


# ---------------------------------------------------------------------------------------------
# C. Claim rendering (D19-03).
# ---------------------------------------------------------------------------------------------


def render_claim_value(value: object) -> str:
    """The one canonical claim-value render: compact, sorted-key JSON."""
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(", ", ": "))


def render_claim(value: object, citation: str) -> str:
    """`**<rendered value>** (source: `<citation>`)` -- self-resolving, no registry indirection."""
    return f"**{render_claim_value(value)}** (source: `{citation}`)"


def _summary_citation(key: str) -> str:
    return f"generated/demo/demo_0_summary.json#/{key}"


def _bullet(label: str, value: object, citation: str) -> str:
    """One `- <label>: <rendered claim>` line -- the single formatting rule every section body
    below reuses, so no branch below hand-assembles a claim line itself."""
    return f"- {label}: {render_claim(value, citation)}"


def _summary_bullet(summary: dict, key: str) -> str:
    return _bullet(key, summary[key], _summary_citation(key))


def _section_body(
    ordinal: int, *, summary: dict, matrix: dict, reuse_matrix: dict, gap_matrix: dict
) -> list[str]:
    """The generated body for one report section, keyed by its spec section 13 ordinal.
    Unprefixed names below are summary keys (D19-01's builder-owns-every-number rule)."""
    if ordinal == 1:
        return [
            _summary_bullet(summary, "hayes_verify_commit"),
            _summary_bullet(summary, "ems_commit"),
        ]
    if ordinal == 2:
        value = matrix["authority_record_path"]
        citation = f"generated/demo/{_MATRIX_FILENAME}#/authority_record_path"
        return [_bullet("authority_record_path", value, citation)]
    if ordinal == 4:
        value = matrix["validation"]["DISCOVERED_CONTROL_COUNT"]
        citation = f"generated/demo/{_MATRIX_FILENAME}#/validation/DISCOVERED_CONTROL_COUNT"
        return [_bullet("DISCOVERED_CONTROL_COUNT", value, citation)]
    if ordinal == 5:
        return [
            _summary_bullet(summary, "machine_ready_count"),
            _summary_bullet(summary, "demo_eligible_count"),
        ]
    if ordinal == 6:
        counts = matrix["derived_counts"]["machine_support_state_counts"]
        base_pointer = (
            f"generated/demo/{_MATRIX_FILENAME}#/derived_counts/machine_support_state_counts"
        )
        return [
            _bullet("UNSUPPORTED", counts["UNSUPPORTED"], f"{base_pointer}/UNSUPPORTED"),
            _bullet("AUTHORITY_GAP", counts["AUTHORITY_GAP"], f"{base_pointer}/AUTHORITY_GAP"),
        ]
    if ordinal == 7:
        return [_summary_bullet(summary, "human_review_control_ids")]
    if ordinal == 9:
        return [_summary_bullet(summary, "generic_cli_demo_ready")]
    if ordinal == 10:
        value = reuse_matrix["component_count"]
        citation = f"generated/demo/{_REUSE_MATRIX_FILENAME}#/component_count"
        return [_bullet("component_count", value, citation)]
    if ordinal == 11:
        value = gap_matrix["gap_count"]
        citation = f"generated/demo/{_GAP_MATRIX_FILENAME}#/gap_count"
        return [_bullet("gap_count", value, citation)]
    if ordinal == 12:
        return [_summary_bullet(summary, "external_target_class")]
    if ordinal == 13:
        return [_summary_bullet(summary, "demo_eligible_control_ids")]
    if ordinal == 14:
        return [
            _summary_bullet(summary, "DEMO_0_STATUS"),
            _summary_bullet(summary, "BLOCKING_REASON"),
        ]
    if ordinal == 15:
        gate_state = summary["next_gate_record"]["gate_state"]
        gate_state_citation = _summary_citation("next_gate_record/gate_state")
        return [
            _summary_bullet(summary, "NEXT_GATE"),
            _bullet("next_gate_record.gate_state", gate_state, gate_state_citation),
        ]
    # ordinals 3 and 8: no generated claim in this plan -- extended by plan 19-05.
    return ["No generated claim in this plan; extended by plan `19-05`."]


# ---------------------------------------------------------------------------------------------
# D. The complete report.
# ---------------------------------------------------------------------------------------------


def build_report(*, repository_root: Path, summary_path: Path, narrative_path: Path) -> str:
    """Emits the title, then the parsed report sections in spec order -- each `## N. Title`
    heading inside a `generated:` region -- with the three narrative blocks merged in after
    sections 3, 13 and 15's own generated regions."""
    repository_root = Path(repository_root)
    if not SPEC_PATH.is_file():
        raise Demo0ReportRefusedError(f"spec: not found at {SPEC_PATH}")
    spec_text = SPEC_PATH.read_text(encoding="utf-8")
    section_titles = parse_report_section_titles(spec_text)

    summary_path = Path(summary_path)
    if not summary_path.is_file():
        raise Demo0ReportRefusedError(f"summary: not found at {summary_path}")
    summary = json.loads(summary_path.read_text(encoding="utf-8"))

    matrix_path = repository_root / "generated" / "demo" / _MATRIX_FILENAME
    reuse_matrix_path = repository_root / "generated" / "demo" / _REUSE_MATRIX_FILENAME
    gap_matrix_path = repository_root / "generated" / "demo" / _GAP_MATRIX_FILENAME
    for path in (matrix_path, reuse_matrix_path, gap_matrix_path):
        if not path.is_file():
            raise Demo0ReportRefusedError(f"artifact: not found at {path}")
    matrix = json.loads(matrix_path.read_text(encoding="utf-8"))
    reuse_matrix = json.loads(reuse_matrix_path.read_text(encoding="utf-8"))
    gap_matrix = json.loads(gap_matrix_path.read_text(encoding="utf-8"))

    narrative = load_narrative(Path(narrative_path))

    lines: list[str] = [
        "<!-- generated:begin -->",
        "# DEMO-0 Current Authority and Supported-Control Reconciliation",
        "<!-- generated:end -->",
        "",
    ]
    for ordinal, title in section_titles:
        lines.append("<!-- generated:begin -->")
        lines.append(f"## {ordinal}. {_title_case(title)}")
        lines.append("")
        lines.extend(
            _section_body(
                ordinal,
                summary=summary,
                matrix=matrix,
                reuse_matrix=reuse_matrix,
                gap_matrix=gap_matrix,
            )
        )
        lines.append("<!-- generated:end -->")
        lines.append("")

        slug = NARRATIVE_ORDINAL_SLUGS.get(ordinal)
        if slug is not None:
            lines.append(f"<!-- narrative:begin {slug} -->")
            lines.append(narrative[slug])
            lines.append(f"<!-- narrative:end {slug} -->")
            lines.append("")

    text = "\n".join(lines).rstrip("\n") + "\n"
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
    try:
        write_report(text, output_path=output_path)
    except Demo0ReportInvalidError as exc:
        print(f"Demo0ReportInvalidError: {exc}", file=sys.stderr)
        return EXIT_REPORT_INVALID
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
