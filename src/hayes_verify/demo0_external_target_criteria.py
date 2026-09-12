"""Write the section 11 external-target eligibility criteria down as criteria, and record that no
target is authorized (Phase 17, D17-13, D17-14, D17-15, D17-16, D17-17).

This module names no target, lists no candidate, and evaluates no criterion. It quotes the eight
spec section 11 bullets verbatim with a stable ID and the kind of evidence a future DEMO-1 review
would need for each, records the four roadmap-mentioned names as not authorized (each cited only
by roadmap line -- never by line text or by any other repository identifier), and hands
`external_target_class = BLOCKED` to Phase 19 with an exact reason. `criteria_evaluated` is always
`False`, `candidates` is always empty, and the writer refuses any attempt to make either otherwise.

This module never imports `hayes_verify.demo0_execution_path_reconciliation` or any module that
reaches the evaluator registry, the evaluator family modules, or the pilot bindings -- it has no
reason to, and doing so would widen its own import closure past what the no-contact proof (below)
can claim. The four roadmap-mentioned names may appear in this module's source only inside the
`NOT_AUTHORIZED_NAMES` tuple and the two entry-specific constants recording one name's prior
authorization and the other's spec reconciliation -- nowhere else in this file's own text.

No-contact proof (D17-16): this module's import closure carries none of the network-capable
modules the test suite's own network-module set names, and reaches `subprocess` only through the
already-allowlisted `hayes_verify.demo0_git_reader` -- proven by
`tests/test_demo0_external_target_criteria.py::
test_no_network_import_in_the_external_target_criteria_module`, which imports
`assert_no_network_reach` from `tests/test_demo0_execution_path_reconciliation.py` by basename
(never copied). Every run of this module's own test file loads `-p tests.aa4_suite_netblock`, so
any socket attempt fails regardless. `NO_CONTACT_CHECKS` below names all three checks by their
resolvable identifiers, per CLAUDE.md's rule that a mitigation must name what enforces it.

Reproduction command (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m hayes_verify.demo0_external_target_criteria
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
from pathlib import Path
from typing import Final

from jsonschema import Draft202012Validator

from hayes_verify.demo0_git_reader import path_git_state, resolve_head_commit
from hayes_verify.demo0_source_classifier import (
    classify_from_git_state,
    eligibility_authority_admission,
)

SCHEMA_VERSION: Final[str] = "1.0.0"

_REPOSITORY_ROOT: Final[Path] = Path(__file__).resolve().parents[2]
SCHEMA_PATH: Final[Path] = (
    _REPOSITORY_ROOT / "schemas" / "demo0_external_target_criteria.schema.json"
)
DEFAULT_OUTPUT_PATH: Final[Path] = (
    _REPOSITORY_ROOT / "generated" / "demo" / "demo_0_external_target_criteria.json"
)

# Built from two parts so no single physical line exceeds the project's 100-column limit --
# matches the exact literal `demo0_execution_path_reconciliation.SPEC_PATH` uses.
SPEC_PATH: Final[Path] = _REPOSITORY_ROOT / (
    "DEMO-0 Current Authority and Supported-Control Reconciliation " "Specification.md"
)
SPEC_SECTION_11_HEADING: Final[str] = "## 11. External Target Criteria"

# The eight section 11 bullets, quoted verbatim (without their leading "- " marker), in the order
# the spec declares them. `load_section_11_criteria` refuses at build time if the live spec text
# no longer matches this tuple exactly (plain `!=`, no normalisation).
SPEC_SECTION_11_CRITERIA: Final[tuple[tuple[str, str], ...]] = (
    ("TGT-CRIT-01", "be outside the EMS/Hayes development baseline;"),
    ("TGT-CRIT-02", "be outside synthetic certification fixtures;"),
    ("TGT-CRIT-03", "have an immutable retrievable revision;"),
    ("TGT-CRIT-04", "be explicitly approved for review;"),
    ("TGT-CRIT-05", "support read-only acquisition;"),
    (
        "TGT-CRIT-06",
        (
            "contain no known restriction that makes the proposed evidence collection "
            "inappropriate;"
        ),
    ),
    ("TGT-CRIT-07", "represent a useful real application;"),
    ("TGT-CRIT-08", "have technology overlap with the selected demo-supported controls."),
)

# D17-13: the kind of evidence a future DEMO-1 review would need to show each criterion met.
# Nothing here is a pass/fail predicate -- TGT-01 defines the filter and does not run it. Keyed by
# the criterion's own two-digit suffix (e.g. "01" for "TGT-CRIT-01").
CRITERION_EVIDENCE_NEEDED: Final[dict[str, str]] = {
    "01": (
        "a recorded repository identity and ownership showing the target is not part of "
        "the EMS or Hayes development baseline"
    ),
    "02": (
        "a recorded repository identity showing the target is not a synthetic "
        "certification fixture"
    ),
    "03": "a commit SHA resolvable by read-only means",
    "04": (
        "a written, dated review approval naming the target, issued by an authorized human"
    ),
    "05": "a read-only acquisition route recorded before any access",
    "06": (
        "a recorded review of licence, confidentiality and access restrictions against the "
        "proposed evidence collection"
    ),
    "07": (
        "a description of the application's purpose and use showing it is a real "
        "application"
    ),
    "08": (
        "a technology inventory of the target set against the supported technologies of "
        "the selected demo-supported controls"
    ),
}

ROADMAP_DOCUMENT_PATH: Final[str] = (
    "EMS_Hayes_Verify_User_Facing_External_Codebase_Demo_Roadmap_2026-09-09.md"
)

# D17-14: the four names appearing in the non-normative roadmap, in the declared exclusion order.
# Every citation to any of these four is a roadmap *line number*, never line text and never any
# other repository identifier (T-17-27) -- checked by `name_confinement_violations` below.
NOT_AUTHORIZED_NAMES: Final[tuple[str, str, str, str]] = (
    "Telerik",
    "PBCONNECT",
    "Hometown",
    "Bluto",
)

# One of the two entry-specific constants this module's source is allowed to carry a name in
# (the other is `TELERIK_SPEC_RECONCILIATION` below). Records that the prior one-run authorization
# for this name expired unused and does not transfer to any future review (CLAUDE.md § Scope).
BLUTO_PRIOR_AUTHORIZATION: Final[dict[str, object]] = {
    "authorization_id": "AA4-BLUTO-ONE-RUN-002",
    "status": "expired unused",
    "transfers": False,
    "source": "CLAUDE.md § Scope",
}

_TELERIK_SPEC_CITATION: Final[str] = f"{SPEC_PATH.name}:274"
# The other entry-specific constant: the recorded reconciliation between spec section 11's
# permission (a previously reviewed candidate may be recorded if current evidence supports it) and
# TGT-01's stricter rule (no target is named as a candidate at all, ever, in this phase). D17-14:
# the stricter requirement governs -- a narrowing of a spec permission, not a violation of any
# spec obligation.
TELERIK_SPEC_RECONCILIATION: Final[dict[str, str]] = {
    "spec_citation": _TELERIK_SPEC_CITATION,
    "statement": (
        "spec section 11 permits recording the previously reviewed Telerik POC as a "
        "candidate if current repository evidence supports it; TGT-01 is stricter (no "
        "target is named as a candidate); the stricter requirement governs, which narrows "
        "a spec permission and violates no spec obligation (D17-14)"
    ),
}

EXTERNAL_TARGET_CLASS_BLOCKED: Final[str] = "BLOCKED"

# D17-16's no-contact confinement patterns: one per excluded name (case-insensitive, escaped), plus
# three generic target-repository-identifier patterns that apply everywhere in the artifact.
_NAME_PATTERNS: Final[dict[str, re.Pattern[str]]] = {
    name: re.compile(re.escape(name), re.IGNORECASE) for name in NOT_AUTHORIZED_NAMES
}
_URL_SCHEME_PATTERN: Final[re.Pattern[str]] = re.compile(r"\b(?:https?|ssh|git)://", re.IGNORECASE)
_GIT_REMOTE_PATTERN: Final[re.Pattern[str]] = re.compile(r"\bgit@", re.IGNORECASE)
_KNOWN_HOST_PATTERN: Final[re.Pattern[str]] = re.compile(
    r"github\.com|gitlab\.|bitbucket\.|dev\.azure\.com", re.IGNORECASE
)
_GENERIC_IDENTIFIER_PATTERNS: Final[tuple[re.Pattern[str], ...]] = (
    _URL_SCHEME_PATTERN,
    _GIT_REMOTE_PATTERN,
    _KNOWN_HOST_PATTERN,
)
TARGET_IDENTIFIER_PATTERNS: Final[tuple[re.Pattern[str], ...]] = tuple(
    _NAME_PATTERNS[name] for name in NOT_AUTHORIZED_NAMES
) + _GENERIC_IDENTIFIER_PATTERNS

# D17-16: the three named no-contact checks, recorded by their own resolvable identifiers rather
# than named only in prose (CLAUDE.md's threat-model rule). Split across string parts so no
# single physical line exceeds the project's 100-column limit.
NO_CONTACT_CHECKS: Final[dict[str, str]] = {
    "import_closure_check": (
        "tests/test_demo0_external_target_criteria.py::"
        "test_no_network_import_in_the_external_target_criteria_module"
    ),
    "netblock_command": (
        "./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock "
        "tests/test_demo0_external_target_criteria.py --basetemp=.pytest-temp-17"
    ),
    "git_verb_allowlist_check": (
        "tests/test_demo0_git_reader.py::test_the_allowlist_is_exactly_the_six_declared_verbs"
    ),
}

EXIT_CRITERIA_INVALID: Final[int] = 3
EXIT_CRITERIA_REFUSED: Final[int] = 6


class ExternalTargetCriteriaInvalidError(ValueError):
    """Raised when the built record fails schema validation or its own semantic self-checks."""


class ExternalTargetCriteriaRefusedError(ValueError):
    """Raised when spec/roadmap text cannot be read, no longer matches verbatim, or a citation
    would have to be fabricated (a candidate list refusal also raises this)."""


# ---------------------------------------------------------------------------------------------
# B. Readers.
# ---------------------------------------------------------------------------------------------


def load_section_11_criteria(spec_path: Path) -> dict:
    """Reads `spec_path`'s bytes, decodes UTF-8, and finds the section 11 heading plus its first
    eight "- " bullets. Refuses -- never rounds a mismatch up to a match -- when the file is
    absent, the heading is missing, or a bullet text is not exactly equal (plain `!=`, no
    normalisation) to `SPEC_SECTION_11_CRITERIA`."""
    if not spec_path.is_file():
        raise ExternalTargetCriteriaRefusedError(f"spec file not found at {spec_path}")

    data = spec_path.read_bytes()
    text = data.decode("utf-8")
    lines = text.splitlines()

    heading_index = None
    for index, line in enumerate(lines):
        if line.strip() == SPEC_SECTION_11_HEADING:
            heading_index = index
            break
    if heading_index is None:
        raise ExternalTargetCriteriaRefusedError(
            f"section 11 heading {SPEC_SECTION_11_HEADING!r} not found in {spec_path}"
        )

    bullets: list[tuple[int, str]] = []
    index = heading_index + 1
    while index < len(lines) and len(bullets) < len(SPEC_SECTION_11_CRITERIA):
        stripped = lines[index].strip()
        if stripped.startswith("- "):
            bullets.append((index + 1, stripped[2:]))
        index += 1

    if len(bullets) != len(SPEC_SECTION_11_CRITERIA):
        raise ExternalTargetCriteriaRefusedError(
            f"expected {len(SPEC_SECTION_11_CRITERIA)} section 11 bullets after the heading, "
            f"found {len(bullets)} in {spec_path}"
        )

    criteria: list[dict] = []
    for (criterion_id, expected_text), (_, actual_text) in zip(
        SPEC_SECTION_11_CRITERIA, bullets
    ):
        if actual_text != expected_text:
            raise ExternalTargetCriteriaRefusedError(
                f"section 11 bullet for {criterion_id} does not match verbatim: "
                f"{actual_text!r} != {expected_text!r}"
            )
        criteria.append({"criterion_id": criterion_id, "spec_text": actual_text})

    return {
        "path": spec_path.name,
        "sha256": hashlib.sha256(data).hexdigest(),
        "lines": {
            "heading_line": heading_index + 1,
            "bullet_lines": [line_number for line_number, _ in bullets],
        },
        "criteria": criteria,
    }


def roadmap_name_citations(roadmap_path: Path, names: tuple[str, ...]) -> dict:
    """Maps each name in `names` to `{"citations": [...], "occurrence_count": int}`, using
    case-insensitive matching per line of `roadmap_path`. `citations` is one `<ROADMAP_DOCUMENT_
    PATH>:<line>` entry per distinct line the name appears on, ascending; `occurrence_count` is
    the total number of case-insensitive hits (a name appearing twice on one line still yields one
    citation but counts two occurrences). Raises Refused if any name has zero occurrences -- a
    citation is never fabricated. The result also carries a top-level `distinct_line_count`: the
    number of distinct lines across the union of every name's citations."""
    if not roadmap_path.is_file():
        raise ExternalTargetCriteriaRefusedError(f"roadmap document not found at {roadmap_path}")

    lines = roadmap_path.read_text(encoding="utf-8").splitlines()
    result: dict[str, object] = {}
    all_distinct_lines: set[int] = set()

    for name in names:
        pattern = re.compile(re.escape(name), re.IGNORECASE)
        occurrence_count = 0
        distinct_lines: list[int] = []
        for line_number, line in enumerate(lines, start=1):
            hits = len(pattern.findall(line))
            if hits:
                occurrence_count += hits
                distinct_lines.append(line_number)

        if occurrence_count == 0:
            raise ExternalTargetCriteriaRefusedError(
                f"{name!r} has zero occurrences in {ROADMAP_DOCUMENT_PATH} -- a citation is "
                "never fabricated"
            )

        all_distinct_lines.update(distinct_lines)
        result[name] = {
            "citations": [
                f"{ROADMAP_DOCUMENT_PATH}:{line_number}" for line_number in distinct_lines
            ],
            "occurrence_count": occurrence_count,
        }

    result["distinct_line_count"] = len(all_distinct_lines)
    return result


def roadmap_document_record(*, repository_root: Path) -> dict:
    """`{"path", "classification", "authority_admitted", "role"}` for the non-normative roadmap
    document, using `path_git_state` plus `classify_from_git_state` plus `eligibility_authority_
    admission` -- the same classification pipeline every other cited source in this phase goes
    through. `authority_admitted` is computed, never asserted: the roadmap is untracked on this
    branch, so its classification is never `PUBLISHED`/`ACTIVATED` and admission is refused."""
    git_state = path_git_state(ROADMAP_DOCUMENT_PATH, repository_root=repository_root)
    classification = classify_from_git_state(ROADMAP_DOCUMENT_PATH, git_state)
    admission = eligibility_authority_admission(
        classification["classification"], source_path=ROADMAP_DOCUMENT_PATH
    )
    return {
        "path": ROADMAP_DOCUMENT_PATH,
        "classification": classification["classification"],
        "authority_admitted": bool(admission["admitted"]),
        "role": (
            "non-normative planning context (its own Part 04); cited only as where a name "
            "appeared, never as evidence (D17-14)"
        ),
    }


# ---------------------------------------------------------------------------------------------
# C. Derivation.
# ---------------------------------------------------------------------------------------------


def derive_external_target_class(candidates: list) -> tuple[str, str]:
    """Raises Refused when `candidates` is non-empty (TGT-01: no target may be named as a
    candidate). Otherwise returns `(EXTERNAL_TARGET_CLASS_BLOCKED, reason)` -- never fabricates a
    different class or a missing approval to avoid `BLOCKED` (spec section 17)."""
    if candidates:
        raise ExternalTargetCriteriaRefusedError(
            "candidates must be empty -- no target may be named as a candidate (TGT-01)"
        )
    return (
        EXTERNAL_TARGET_CLASS_BLOCKED,
        (
            "no external target is named, approved or evaluated: the eight section 11 "
            "criteria are defined as criteria only, the candidate list is empty, and no "
            "explicit review approval for any target exists (TGT-01; spec section 17: do "
            "not fabricate missing information to avoid BLOCKED)"
        ),
    )


# ---------------------------------------------------------------------------------------------
# D. The complete artifact.
# ---------------------------------------------------------------------------------------------


def build_external_target_criteria(*, repository_root: Path) -> dict:
    """Builds the full record, in this declared key order. Refuses -- via `load_section_11_
    criteria` or `roadmap_name_citations` -- rather than proceeding, if the live spec or roadmap
    text no longer matches what this module expects."""
    spec_info = load_section_11_criteria(SPEC_PATH)
    head = resolve_head_commit(repository_root=repository_root)

    criteria: list[dict] = []
    for entry in spec_info["criteria"]:
        criterion_id = entry["criterion_id"]
        criteria.append(
            {
                "criterion_id": criterion_id,
                "spec_text": entry["spec_text"],
                "evidence_needed_for_demo1": CRITERION_EVIDENCE_NEEDED[criterion_id[-2:]],
            }
        )

    roadmap_path = repository_root / ROADMAP_DOCUMENT_PATH
    name_citations = roadmap_name_citations(roadmap_path, NOT_AUTHORIZED_NAMES)
    roadmap_distinct_line_count = name_citations["distinct_line_count"]

    not_authorized: list[dict] = []
    for name in NOT_AUTHORIZED_NAMES:
        entry_citations = name_citations[name]
        not_authorized.append(
            {
                "name": name,
                "roadmap_citations": list(entry_citations["citations"]),
                "occurrence_count": entry_citations["occurrence_count"],
                "basis": (
                    "appeared in non-normative roadmap material; appearance authorizes "
                    "nothing (spec section 11)"
                ),
                "prior_authorization": (
                    dict(BLUTO_PRIOR_AUTHORIZATION) if name == "Bluto" else None
                ),
                "spec_reconciliation": (
                    dict(TELERIK_SPEC_RECONCILIATION) if name == "Telerik" else None
                ),
            }
        )

    roadmap_document = roadmap_document_record(repository_root=repository_root)
    candidates: list = []
    external_target_class, external_target_class_reason = derive_external_target_class(candidates)

    return {
        "schema_version": SCHEMA_VERSION,
        "hayes_verify_commit": head["commit"],
        "spec_source": {
            "path": spec_info["path"],
            "sha256": spec_info["sha256"],
            "heading_line": spec_info["lines"]["heading_line"],
            "bullet_lines": spec_info["lines"]["bullet_lines"],
        },
        "criteria": criteria,
        "criteria_evaluated": False,
        "candidates": candidates,
        "not_authorized_by_roadmap_mention": not_authorized,
        "roadmap_distinct_line_count": roadmap_distinct_line_count,
        "roadmap_document": roadmap_document,
        "external_target_class": external_target_class,
        "external_target_class_reason": external_target_class_reason,
        "no_contact": dict(NO_CONTACT_CHECKS),
    }


# ---------------------------------------------------------------------------------------------
# E. Checks and writer.
# ---------------------------------------------------------------------------------------------


def _walk_json_strings(node: object, path: str):
    """Yields `(json_path, value)` for every string leaf reachable from `node`, walking dicts and
    lists only -- never following into a non-JSON Python object."""
    if isinstance(node, dict):
        for key, value in node.items():
            yield from _walk_json_strings(value, f"{path}.{key}")
    elif isinstance(node, list):
        for index, value in enumerate(node):
            yield from _walk_json_strings(value, f"{path}[{index}]")
    elif isinstance(node, str):
        yield path, node


def name_confinement_violations(record: dict) -> list[str]:
    """Walks every key and string value of `record` with its JSON path. A string at or under
    `not_authorized_by_roadmap_mention[i]` may match only entry `i`'s own declared name pattern;
    every other string in the whole record -- including every OTHER entry's strings -- may match
    no `TARGET_IDENTIFIER_PATTERNS` entry at all. Each violation names its path and what matched."""
    exclusion_list = record.get("not_authorized_by_roadmap_mention") or []
    own_name_by_prefix: dict[str, str] = {}
    for index, entry in enumerate(exclusion_list):
        name = entry.get("name") if isinstance(entry, dict) else None
        if isinstance(name, str):
            own_name_by_prefix[f"$.not_authorized_by_roadmap_mention[{index}]"] = name

    violations: list[str] = []
    for path, value in _walk_json_strings(record, "$"):
        exempt_name: str | None = None
        for prefix, name in own_name_by_prefix.items():
            if path == prefix or path.startswith(f"{prefix}."):
                exempt_name = name
                break

        for name in NOT_AUTHORIZED_NAMES:
            if name == exempt_name:
                continue
            if _NAME_PATTERNS[name].search(value):
                violations.append(f"{path}: matches the pattern for name {name!r}: {value!r}")

        for pattern in _GENERIC_IDENTIFIER_PATTERNS:
            if pattern.search(value):
                violations.append(
                    f"{path}: matches a generic target-identifier pattern {pattern.pattern!r}: "
                    f"{value!r}"
                )

    return violations


def _semantic_contradictions(record: dict) -> list[str]:
    """Runs, in order: (1) the criteria ids or texts differ from the constants; (2) `candidates`
    is non-empty; (3) the exclusion names differ from `NOT_AUTHORIZED_NAMES` in order; (4) any
    name-confinement violation; (5) the class or reason differs from `derive_external_target_
    class(record["candidates"])`."""
    problems: list[str] = []

    expected_criteria = [
        {"criterion_id": criterion_id, "spec_text": text}
        for criterion_id, text in SPEC_SECTION_11_CRITERIA
    ]
    actual_criteria = [
        {"criterion_id": item.get("criterion_id"), "spec_text": item.get("spec_text")}
        for item in (record.get("criteria") or [])
    ]
    if actual_criteria != expected_criteria:
        problems.append("criteria ids or texts differ from SPEC_SECTION_11_CRITERIA")

    candidates = record.get("candidates")
    if candidates:
        problems.append("candidates is non-empty")

    exclusion = record.get("not_authorized_by_roadmap_mention") or []
    actual_names = [entry.get("name") for entry in exclusion]
    if actual_names != list(NOT_AUTHORIZED_NAMES):
        problems.append("exclusion names differ from NOT_AUTHORIZED_NAMES in order")

    problems.extend(
        f"name confinement violation -- {violation}"
        for violation in name_confinement_violations(record)
    )

    if not candidates:
        recomputed_class, recomputed_reason = derive_external_target_class([])
        if record.get("external_target_class") != recomputed_class:
            problems.append("external_target_class differs from derive_external_target_class")
        if record.get("external_target_class_reason") != recomputed_reason:
            problems.append(
                "external_target_class_reason differs from derive_external_target_class"
            )

    return problems


def write_external_target_criteria(record: dict, *, output_path: Path) -> None:
    """Schema validation, then `_semantic_contradictions`, then an atomic `.tmp` write plus
    `os.replace` with unlink-on-failure -- the same three-guard shape every writer in this module
    family uses."""
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    validator = Draft202012Validator(schema)
    errors = sorted(validator.iter_errors(record), key=lambda error: list(error.path))
    if errors:
        first = errors[0]
        raise ExternalTargetCriteriaInvalidError(f"{first.json_path}: {first.message}")

    contradictions = _semantic_contradictions(record)
    if contradictions:
        raise ExternalTargetCriteriaInvalidError(contradictions[0])

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = output_path.with_name(output_path.name + ".tmp")
    try:
        with tmp_path.open("w", encoding="utf-8", newline="\n") as handle:
            json.dump(record, handle, indent=2, sort_keys=False, ensure_ascii=False)
            handle.write("\n")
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
    """Builds and writes the external target criteria artifact to `--output` (default
    `DEFAULT_OUTPUT_PATH`). Returns `EXIT_CRITERIA_REFUSED` (6) if the spec/roadmap text cannot be
    read as expected, `EXIT_CRITERIA_INVALID` (3) if the built record fails schema validation or
    its own semantic checks, else 0. Reproduction (never a bare `python`, T-1-28) is always via
    `./.venv/Scripts/python.exe -m hayes_verify.demo0_external_target_criteria`."""
    parser = argparse.ArgumentParser(
        description="Build the external target eligibility criteria artifact (TGT-01)."
    )
    parser.add_argument(
        "--output",
        default=None,
        help="Criteria artifact output path (default: DEFAULT_OUTPUT_PATH).",
    )
    args = parser.parse_args(argv)
    output_path = Path(args.output) if args.output is not None else DEFAULT_OUTPUT_PATH

    try:
        record = build_external_target_criteria(repository_root=_REPOSITORY_ROOT)
    except ExternalTargetCriteriaRefusedError as exc:
        print(f"ExternalTargetCriteriaRefusedError: {exc}", file=sys.stderr)
        return EXIT_CRITERIA_REFUSED
    try:
        write_external_target_criteria(record, output_path=output_path)
    except ExternalTargetCriteriaInvalidError as exc:
        print(f"ExternalTargetCriteriaInvalidError: {exc}", file=sys.stderr)
        return EXIT_CRITERIA_INVALID
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
